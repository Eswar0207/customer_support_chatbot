from __future__ import annotations

from dataclasses import dataclass
from math import sqrt

from .utils import tokenize


@dataclass
class MatchResult:
    entry: dict
    score: float


class SemanticMatcher:
    def __init__(self, faq_entries: list[dict]):
        self.entries = faq_entries

    def _vectorize(self, text: str) -> dict[str, int]:
        vector: dict[str, int] = {}
        for token in tokenize(text):
            vector[token] = vector.get(token, 0) + 1
        return vector

    def _cosine_similarity(self, left: dict[str, int], right: dict[str, int]) -> float:
        common = set(left) & set(right)
        numerator = sum(left[token] * right[token] for token in common)
        left_norm = sqrt(sum(value * value for value in left.values()))
        right_norm = sqrt(sum(value * value for value in right.values()))
        if left_norm == 0 or right_norm == 0:
            return 0.0
        return numerator / (left_norm * right_norm)

    def search(self, message: str, intent: str | None = None) -> MatchResult:
        query_vector = self._vectorize(message)
        best_entry = self.entries[0]
        best_score = -1.0

        for entry in self.entries:
            candidate_text = " ".join(
                [entry["question"], entry["answer"], " ".join(entry.get("keywords", []))]
            )
            score = self._cosine_similarity(query_vector, self._vectorize(candidate_text))

            if intent and entry.get("intent") == intent:
                score += 0.15

            if score > best_score:
                best_score = score
                best_entry = entry

        return MatchResult(entry=best_entry, score=round(best_score, 3))
