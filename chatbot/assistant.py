"""Chatbot orchestration module for sports Q&A."""

from typing import Dict


SYSTEM_PROMPT = (
    "You are MyKrida AI assistant. Help users learn sports rules, training pathways, "
    "competition discovery, and sports career guidance."
)


def answer_query(question: str) -> Dict[str, str]:
    # Replace this with GPT provider integration in production.
    return {
        "question": question,
        "answer": "MyKrida assistant is configured. Integrate your GPT provider in ml/chatbot/assistant.py."
    }
