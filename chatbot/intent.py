from __future__ import annotations

from dataclasses import dataclass

from .utils import normalize_text, tokenize

try:
    import spacy  # type: ignore
except ImportError:  # pragma: no cover - optional dependency
    spacy = None

try:
    from transformers import pipeline  # type: ignore
except ImportError:  # pragma: no cover - optional dependency
    pipeline = None


@dataclass
class IntentResult:
    intent: str
    confidence: float
    source: str


class IntentRecognizer:
    def __init__(self, faq_entries: list[dict]):
        self.intent_keywords = {
            entry["intent"]: entry.get("keywords", []) for entry in faq_entries
        }
        self._nlp = self._load_spacy_model()
        self._zero_shot = self._load_zero_shot_pipeline()
        self.labels = list(self.intent_keywords.keys())

    def _load_spacy_model(self):
        if spacy is None:
            return None
        for model_name in ("en_core_web_sm", "en_core_web_md"):
            try:
                return spacy.load(model_name)
            except Exception:
                continue
        return None

    def _load_zero_shot_pipeline(self):
        if pipeline is None:
            return None
        try:
            return pipeline(
                "zero-shot-classification",
                model="facebook/bart-large-mnli",
            )
        except Exception:
            return None

    def _extract_terms(self, text: str) -> set[str]:
        normalized = normalize_text(text)
        if self._nlp is None:
            return set(tokenize(normalized))

        doc = self._nlp(normalized)
        return {
            token.lemma_.lower()
            for token in doc
            if not token.is_stop and not token.is_punct and token.lemma_.strip()
        }

    def _keyword_match(self, message: str) -> IntentResult:
        normalized_message = f" {normalize_text(message)} "
        terms = self._extract_terms(message)
        best_intent = "unknown"
        best_score = 0.0

        for intent, keywords in self.intent_keywords.items():
            keyword_terms = set()
            phrase_bonus = 0.0
            for keyword in keywords:
                keyword_terms.update(self._extract_terms(keyword))
                normalized_keyword = normalize_text(keyword)
                if normalized_keyword and f" {normalized_keyword} " in normalized_message:
                    phrase_bonus = max(phrase_bonus, 0.35)
            overlap = len(terms & keyword_terms)
            token_score = overlap / max(len(terms), 1)
            score = min(token_score + phrase_bonus, 1.0)
            if score > best_score:
                best_score = score
                best_intent = intent

        return IntentResult(
            intent=best_intent if best_score > 0 else "unknown",
            confidence=round(best_score, 3),
            source="keyword",
        )

    def _zero_shot_match(self, message: str) -> IntentResult | None:
        if self._zero_shot is None or not self.labels:
            return None

        try:
            result = self._zero_shot(message, candidate_labels=self.labels)
        except Exception:
            return None

        if not result["labels"]:
            return None

        return IntentResult(
            intent=result["labels"][0],
            confidence=round(float(result["scores"][0]), 3),
            source="transformers",
        )

    def predict(self, message: str) -> IntentResult:
        zero_shot_result = self._zero_shot_match(message)
        keyword_result = self._keyword_match(message)

        if zero_shot_result and zero_shot_result.confidence >= max(keyword_result.confidence, 0.5):
            return zero_shot_result
        return keyword_result
