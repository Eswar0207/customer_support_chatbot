from __future__ import annotations

from chatbot import CustomerSupportChatbot


def main() -> None:
    chatbot = CustomerSupportChatbot()
    sample_queries = [
        "I forgot my password. How do I log in again?",
        "Where can I see if my package has shipped?",
        "Can I get my money back after delivery?",
        "How long will shipping take?",
        "I want to change my email address on the account.",
        "Do you support gift wrapping?",
    ]

    print("Customer Support Chatbot Demo")
    print("=" * 32)
    for query in sample_queries:
        result = chatbot.respond(query)
        print(f"User: {query}")
        print(f"Bot : {result['response']}")
        print(
            "Meta: "
            f"intent={result['intent']} "
            f"intent_confidence={result['intent_confidence']:.3f} "
            f"faq_id={result['matched_faq_id']} "
            f"faq_score={result['faq_score']:.3f}"
        )
        print("-" * 32)


if __name__ == "__main__":
    main()
