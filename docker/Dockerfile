# Ugentic Sandbox Container
# Secure isolated environment for agent-generated code execution
# Phase 2: Code Execution Migration

FROM python:3.12-slim

LABEL maintainer="Ugentic Project"
LABEL description="Secure sandbox for AI agent code execution"
LABEL version="2.0"

# Security: Create non-root user
RUN useradd -m -u 1000 -s /bin/bash sandbox && \
    mkdir -p /code /tools /output && \
    chown -R sandbox:sandbox /code /output

# Install minimal dependencies for IT diagnostic tools
RUN pip install --no-cache-dir \
    psutil==5.9.8 \
    requests==2.31.0 \
    && rm -rf /root/.cache/pip

# Copy tools directory (read-only in container)
COPY --chown=root:root tools/ /tools/
RUN chmod -R 555 /tools

# Security: Remove potentially dangerous binaries
RUN rm -f /usr/bin/wget /usr/bin/curl 2>/dev/null || true

# Switch to non-root user
USER sandbox
WORKDIR /code

# Environment variables
ENV PYTHONUNBUFFERED=1
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONPATH=/tools

# Default command - will be overridden per execution
CMD ["python", "-c", "print('Sandbox ready')"]
