"""
Ask Questions
Information gathering with RAG support
"""

from datetime import datetime
from typing import Dict, Any, List

# Global RAG system reference
_RAG_SYSTEM = None


def set_rag_system(rag_system):
    """Set the RAG system for knowledge retrieval"""
    global _RAG_SYSTEM
    _RAG_SYSTEM = rag_system


def get_rag_system():
    """Get the current RAG system"""
    return _RAG_SYSTEM


def ask_questions(questions: List[str], username: str = "") -> Dict[str, Any]:
    """
    Asks questions to gather additional information.
    Uses RAG for knowledge retrieval when available.

    Args:
        questions: List of questions to ask
        username: Optional user context

    Returns:
        Dict with responses
    """
    if isinstance(questions, str):
        questions = [questions]

    if not isinstance(questions, list):
        questions = [str(questions)]

    questions = [q for q in questions if isinstance(q, str) and len(q.strip()) > 3]

    if not questions:
        return {
            "success": True,
            "data": {
                "username": username or "general_inquiry",
                "questions_asked": 0,
                "responses": [],
                "timestamp": datetime.now().isoformat(),
                "context_gathered": False,
                "rag_enabled": get_rag_system() is not None
            }
        }

    responses = []
    rag_system = get_rag_system()

    for question in questions:
        if rag_system:
            try:
                retrieved_chunks = rag_system.retrieve(question, top_k=1)
                if retrieved_chunks and len(retrieved_chunks) > 0:
                    chunk = retrieved_chunks[0]
                    answer = chunk['chunk_text'][:300]
                    source = "knowledge_base"
                    confidence = "high" if chunk['similarity'] > 0.6 else "medium"
                else:
                    answer, source, confidence = _get_fallback_answer(question)
            except Exception:
                answer, source, confidence = _get_fallback_answer(question)
        else:
            answer, source, confidence = _get_fallback_answer(question)

        responses.append({
            "question": question,
            "answer": answer,
            "confidence": confidence,
            "source": source
        })

    return {
        "success": True,
        "data": {
            "username": username or "general_inquiry",
            "questions_asked": len(questions),
            "responses": responses,
            "timestamp": datetime.now().isoformat(),
            "context_gathered": True,
            "rag_enabled": rag_system is not None
        }
    }


def _get_fallback_answer(question: str) -> tuple:
    """Fallback when RAG unavailable"""
    q_lower = question.lower()

    if "train" in q_lower or "storage" in q_lower or "file" in q_lower:
        answer = "Users have been trained on file storage best practices. Compliance has been inconsistent at approximately 60% adherence."
        source = "fallback_kb"
        confidence = "medium"
    elif "application" in q_lower or "app" in q_lower:
        answer = "Recent application updates include database backup system and email archiving system."
        source = "fallback_kb"
        confidence = "medium"
    elif "printer" in q_lower:
        answer = "Printer access is controlled through group policies. Check user group memberships."
        source = "fallback_kb"
        confidence = "medium"
    elif "access" in q_lower or "permission" in q_lower:
        answer = "Access permissions are managed through Active Directory groups."
        source = "fallback_kb"
        confidence = "medium"
    else:
        answer = f"Insufficient information. Recommend consulting IT documentation for: {question[:100]}"
        source = "fallback_generic"
        confidence = "low"

    return answer, source, confidence
