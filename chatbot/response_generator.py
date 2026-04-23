from __future__ import annotations


class ResponseGenerator:
    def generate(
        self,
        message: str,
        faq_entry: dict,
        intent: str,
        intent_confidence: float,
        match_score: float,
    ) -> str:
        if intent == "unknown" and match_score < 0.2:
            return (
                "I want to make sure I give you the right help. "
                "Could you clarify whether you need help with your account, order status, shipping, refunds, or password access?"
            )

        if match_score < 0.15:
            return (
                "I could not find a confident FAQ match for that request. "
                "Please share a little more detail, and a support agent can assist further if needed."
            )

        answer = faq_entry["answer"]
        return (
            f"{answer} "
            f"(intent={intent}, intent_confidence={intent_confidence:.3f}, faq_match={match_score:.3f})"
        )
