# Customer Support Chatbot

This project implements an automated customer support chatbot that:

- recognizes user intent
- performs FAQ semantic matching
- generates safe, grounded responses
- exposes both a CLI demo and a FastAPI API

The stack is designed to work in lightweight local environments while also supporting richer NLP tooling:

- Python
- spaCy (optional)
- Transformers (optional)
- Rasa project skeleton (optional)

## Project Structure

```text
customer_support_chatbot/
  app.py
  demo.py
  requirements.txt
  data/
    faqs.json
  chatbot/
    __init__.py
    engine.py
    intent.py
    semantic_matcher.py
    response_generator.py
    utils.py
  rasa_project/
    config.yml
    domain.yml
    data/
      nlu.yml
      rules.yml
```

## Run CLI Demo

```powershell
..\ .venv\Scripts\python.exe demo.py
```

From the project folder:

```powershell
..\ .venv\Scripts\python.exe demo.py
```

If you prefer, replace that with your system `python`.

## Run API

```powershell
..\ .venv\Scripts\python.exe app.py
```

Then POST to `http://127.0.0.1:8000/chat` with:

```json
{
  "message": "How can I reset my password?"
}
```

## Optional NLP Enhancements

- If `spaCy` is installed, tokenization and lemma-aware normalization improve matching.
- If `transformers` is installed, zero-shot intent classification is used when available.
- If `rasa` is installed, the `rasa_project/` directory can be trained separately for production dialogue workflows.

## Notes

This implementation stays grounded in the FAQ database. If confidence is low, it falls back to a clarification-style support response instead of hallucinating unsupported policy details.

## Sample Output

Here is an example of what the CLI demo produces:

```text
User: I forgot my password
Bot : You can reset your password using the "Forgot Password" link on the login page. An email with reset instructions will be sent to you. (intent=password_reset, intent_confidence=0.683, faq_match=0.564)
Meta: intent=password_reset intent_confidence=0.683 faq_id=password_reset faq_score=0.564
--------------------------------
User: Where can I see if my package has shipped?
Bot : You can check your order status from the Orders section of your account dashboard using your order ID. (intent=order_status, intent_confidence=0.794, faq_match=0.460)
Meta: intent=order_status intent_confidence=0.794 faq_id=order_status faq_score=0.460
--------------------------------
User: Do you support gift wrapping?
Bot : I want to make sure I give you the right help. Could you clarify whether you need help with your account, order status, shipping, refunds, or password access?
Meta: intent=unknown intent_confidence=0.000 faq_id=account_update faq_score=0.116
--------------------------------
```
