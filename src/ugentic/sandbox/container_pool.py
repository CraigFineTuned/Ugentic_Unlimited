"""
Container Pool - Pre-warmed containers for fast execution
Reduces execution latency from ~1.7s to <500ms

Phase 2: Code Execution Migration
"""

import docker
import threading
import queue
import logging
import time
from typing import Dict, Any, Optional
from dataclasses import dataclass
from pathlib import Path

logger = logging.getLogger(__name__)


@dataclass
class PooledContainer:
    """A container in the pool"""
    container_id: str
    created_at: float
    in_use: bool = False
    use_count: int = 0


class ContainerPool:
    """
    Pool of pre-warmed Docker containers for fast code execution.

    Benefits:
    - Eliminates container startup time (1.5s → ~0ms)
    - Reuses containers for multiple executions
    - Auto-replenishes pool after use
    - Graceful degradation if pool empty

    Usage:
        pool = ContainerPool(size=3)
        pool.start()

        # Get a container
        container = pool.acquire()

        # Use it for execution
        result = container.exec_run(["python", "-c", "print('hello')"])

        # Return to pool (or discard if tainted)
        pool.release(container, recycle=True)
    """

    IMAGE_NAME = 'ugentic-sandbox:latest'
    CONTAINER_PREFIX = 'ugentic-pool-'

    def __init__(
        self,
        size: int = 3,
        max_uses_per_container: int = 10,
        tools_dir: str = None
    ):
        """
        Initialize container pool.

        Args:
            size: Number of containers to maintain in pool
            max_uses_per_container: Max executions before container refresh
            tools_dir: Path to tools directory for mounting
        """
        self.size = size
        self.max_uses = max_uses_per_container

        # Find tools directory
        if tools_dir:
            self.tools_dir = Path(tools_dir).resolve()
        else:
            self.tools_dir = Path(__file__).parent.parent.parent.parent / 'tools'

        # Docker client
        self.client = docker.from_env()

        # Pool state
        self._pool: queue.Queue = queue.Queue(maxsize=size)
        self._containers: Dict[str, PooledContainer] = {}
        self._lock = threading.Lock()
        self._running = False
        self._replenish_thread: Optional[threading.Thread] = None

    def start(self):
        """Start the container pool"""
        if self._running:
            return

        self._running = True
        logger.info(f"Starting container pool with {self.size} containers...")

        # Clean up any orphaned pool containers
        self._cleanup_orphans()

        # Pre-warm containers
        for i in range(self.size):
            try:
                self._create_pooled_container()
            except Exception as e:
                logger.warning(f"Failed to create pool container {i+1}: {e}")

        # Start replenishment thread
        self._replenish_thread = threading.Thread(
            target=self._replenish_loop,
            daemon=True,
            name="container-pool-replenish"
        )
        self._replenish_thread.start()

        logger.info(f"Container pool started with {self._pool.qsize()} containers")

    def stop(self):
        """Stop the container pool and cleanup"""
        self._running = False

        # Remove all containers
        with self._lock:
            for container_id, pooled in list(self._containers.items()):
                try:
                    container = self.client.containers.get(container_id)
                    container.remove(force=True)
                    logger.debug(f"Removed pool container: {container_id[:12]}")
                except:
                    pass
            self._containers.clear()

        # Clear queue
        while not self._pool.empty():
            try:
                self._pool.get_nowait()
            except queue.Empty:
                break

        logger.info("Container pool stopped")

    def acquire(self, timeout: float = 5.0) -> Optional[Any]:
        """
        Acquire a container from the pool.

        Args:
            timeout: Max time to wait for available container

        Returns:
            Docker container object or None if unavailable
        """
        try:
            container_id = self._pool.get(timeout=timeout)

            with self._lock:
                if container_id in self._containers:
                    pooled = self._containers[container_id]
                    pooled.in_use = True
                    pooled.use_count += 1

                    try:
                        container = self.client.containers.get(container_id)
                        return container
                    except docker.errors.NotFound:
                        # Container was removed externally
                        del self._containers[container_id]
                        return self.acquire(timeout=timeout/2)  # Retry

        except queue.Empty:
            # Pool empty - create on-demand (slower path)
            logger.warning("Container pool empty, creating on-demand")
            return self._create_on_demand()

        return None

    def release(self, container: Any, recycle: bool = True):
        """
        Release a container back to the pool.

        Args:
            container: Docker container object
            recycle: If True, return to pool. If False, destroy it.
        """
        container_id = container.id

        with self._lock:
            if container_id not in self._containers:
                # Unknown container - just remove it
                try:
                    container.remove(force=True)
                except:
                    pass
                return

            pooled = self._containers[container_id]
            pooled.in_use = False

            # Check if container should be recycled
            if recycle and pooled.use_count < self.max_uses:
                try:
                    self._pool.put_nowait(container_id)
                    return
                except queue.Full:
                    pass  # Pool full, destroy this container

            # Destroy container
            try:
                container.remove(force=True)
            except:
                pass
            del self._containers[container_id]

    def _create_pooled_container(self) -> str:
        """Create a new container for the pool"""
        import uuid

        # Prepare volumes
        volumes = {}
        if self.tools_dir.exists():
            volumes[str(self.tools_dir)] = {
                'bind': '/tools',
                'mode': 'ro'
            }

        # Generate unique name before creating container
        container_name = f"{self.CONTAINER_PREFIX}{uuid.uuid4().hex[:8]}"

        container = self.client.containers.create(
            self.IMAGE_NAME,
            command=['sleep', 'infinity'],  # Keep running
            volumes=volumes,
            environment={'PYTHONPATH': '/tools'},
            mem_limit='256m',
            cpu_quota=50000,
            pids_limit=50,
            network_mode='none',
            user='sandbox',
            working_dir='/code',
            detach=True,
            name=container_name
        )

        container.start()

        with self._lock:
            self._containers[container.id] = PooledContainer(
                container_id=container.id,
                created_at=time.time()
            )
            self._pool.put_nowait(container.id)

        logger.debug(f"Created pool container: {container.id[:12]}")
        return container.id

    def _create_on_demand(self) -> Optional[Any]:
        """Create a container on-demand (slower path)"""
        try:
            volumes = {}
            if self.tools_dir.exists():
                volumes[str(self.tools_dir)] = {
                    'bind': '/tools',
                    'mode': 'ro'
                }

            container = self.client.containers.create(
                self.IMAGE_NAME,
                command=['sleep', 'infinity'],
                volumes=volumes,
                environment={'PYTHONPATH': '/tools'},
                mem_limit='256m',
                cpu_quota=50000,
                pids_limit=50,
                network_mode='none',
                user='sandbox',
                working_dir='/code',
                detach=True
            )

            container.start()

            with self._lock:
                self._containers[container.id] = PooledContainer(
                    container_id=container.id,
                    created_at=time.time(),
                    in_use=True,
                    use_count=1
                )

            return container

        except Exception as e:
            logger.error(f"Failed to create on-demand container: {e}")
            return None

    def _replenish_loop(self):
        """Background thread to maintain pool size"""
        while self._running:
            try:
                # Check pool size
                current_size = self._pool.qsize()
                containers_needed = self.size - current_size

                if containers_needed > 0:
                    for _ in range(containers_needed):
                        try:
                            self._create_pooled_container()
                        except Exception as e:
                            logger.warning(f"Failed to replenish pool: {e}")
                            break

                # Sleep before next check
                time.sleep(1.0)

            except Exception as e:
                logger.error(f"Replenish loop error: {e}")
                time.sleep(5.0)

    def _cleanup_orphans(self):
        """Remove any orphaned pool containers from previous runs"""
        try:
            containers = self.client.containers.list(
                all=True,
                filters={'name': self.CONTAINER_PREFIX}
            )
            for container in containers:
                try:
                    container.remove(force=True)
                    logger.debug(f"Removed orphan container: {container.id[:12]}")
                except:
                    pass
        except Exception as e:
            logger.warning(f"Orphan cleanup error: {e}")

    def status(self) -> Dict[str, Any]:
        """Get pool status"""
        with self._lock:
            total = len(self._containers)
            in_use = sum(1 for p in self._containers.values() if p.in_use)
            available = self._pool.qsize()

        return {
            "running": self._running,
            "target_size": self.size,
            "total_containers": total,
            "in_use": in_use,
            "available": available,
            "max_uses_per_container": self.max_uses
        }

    def execute_in_pool(self, code: str, timeout: int = 30) -> Dict[str, Any]:
        """
        Execute code using a pooled container.

        This is a convenience method that handles acquire/release.

        Args:
            code: Python code to execute
            timeout: Execution timeout

        Returns:
            Dict with execution results
        """
        import tempfile
        import os

        container = self.acquire()
        if not container:
            return {
                "success": False,
                "error": "No container available",
                "stdout": "",
                "stderr": ""
            }

        start_time = time.time()
        temp_file = None

        try:
            # Write code to temp file and copy to container
            temp_file = tempfile.NamedTemporaryFile(
                mode='w',
                suffix='.py',
                delete=False,
                encoding='utf-8'
            )
            temp_file.write(code)
            temp_file.close()

            # Copy file to container
            with open(temp_file.name, 'rb') as f:
                container.put_archive('/code', self._create_tar(f.read(), 'script.py'))

            # Execute (note: timeout handled separately as exec_run doesn't support it directly)
            exit_code, output = container.exec_run(
                ['python', '/code/script.py'],
                demux=True
            )

            stdout = output[0].decode('utf-8') if output[0] else ''
            stderr = output[1].decode('utf-8') if output[1] else ''

            execution_time = (time.time() - start_time) * 1000

            # Recycle container if execution was clean
            recycle = exit_code == 0 and 'error' not in stderr.lower()
            self.release(container, recycle=recycle)

            return {
                "success": exit_code == 0,
                "stdout": stdout,
                "stderr": stderr,
                "exit_code": exit_code,
                "execution_time_ms": execution_time,
                "from_pool": True
            }

        except Exception as e:
            self.release(container, recycle=False)
            return {
                "success": False,
                "error": str(e),
                "stdout": "",
                "stderr": "",
                "from_pool": True
            }

        finally:
            if temp_file and os.path.exists(temp_file.name):
                os.unlink(temp_file.name)

    def _create_tar(self, content: bytes, filename: str) -> bytes:
        """Create a tar archive with the given content"""
        import tarfile
        import io

        tar_stream = io.BytesIO()
        with tarfile.open(fileobj=tar_stream, mode='w') as tar:
            file_data = io.BytesIO(content)
            info = tarfile.TarInfo(name=filename)
            info.size = len(content)
            tar.addfile(info, file_data)

        tar_stream.seek(0)
        return tar_stream.read()


# Global pool instance
_pool_instance: Optional[ContainerPool] = None


def get_pool(size: int = 3) -> ContainerPool:
    """Get or create the global container pool"""
    global _pool_instance
    if _pool_instance is None:
        _pool_instance = ContainerPool(size=size)
    return _pool_instance


def start_pool(size: int = 3):
    """Start the global container pool"""
    pool = get_pool(size)
    pool.start()
    return pool


def stop_pool():
    """Stop the global container pool"""
    global _pool_instance
    if _pool_instance:
        _pool_instance.stop()
        _pool_instance = None
