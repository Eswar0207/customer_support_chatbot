from __future__ import annotations

from pathlib import Path

from .intent import IntentRecognizer
from .response_generator import ResponseGenerator
from .semantic_matcher import SemanticMatcher
from .utils import load_json


class CustomerSupportChatbot:
    def __init__(self, faq_path: str | None = None):
        base_dir = Path(__file__).resolve().parents[1]
        data_path = Path(faq_path) if faq_path else base_dir / "data" / "faqs.json"
        self.faq_entries = load_json(data_path)
        self.intent_recognizer = IntentRecognizer(self.faq_entries)
        self.semantic_matcher = SemanticMatcher(self.faq_entries)
        self.response_generator = ResponseGenerator()

    def respond(self, message: str) -> dict:
        intent_result = self.intent_recognizer.predict(message)
        match_result = self.semantic_matcher.search(
            message, None if intent_result.intent == "unknown" else intent_result.intent
        )
        response = self.response_generator.generate(
            message=message,
            faq_entry=match_result.entry,
            intent=intent_result.intent,
            intent_confidence=intent_result.confidence,
            match_score=match_result.score,
        )
        return {
            "query": message,
            "intent": intent_result.intent,
            "intent_confidence": intent_result.confidence,
            "intent_source": intent_result.source,
            "matched_faq_id": match_result.entry["id"],
            "matched_question": match_result.entry["question"],
            "faq_score": match_result.score,
            "response": response,
        }
