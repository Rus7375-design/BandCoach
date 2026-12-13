"""Claude client with an on-disk cache keyed by a hash of the prompt.

The key is read from ANTHROPIC_API_KEY and the model from LLM_MODEL (both via .env).
Reruns of the evaluation hit the cache and spend no requests.
"""

from __future__ import annotations

import hashlib
import json
import os
from pathlib import Path

from dotenv import load_dotenv

load_dotenv()

DEFAULT_MODEL = "claude-haiku-5-5"
CACHE_DIR = Path(os.getenv("BANDCOACH_CACHE_DIR", "cache/llm"))
MAX_TOKENS = 4000

_client = None


class LLMError(RuntimeError):
    """The API call failed (no key, network, rate limit after retries, refusal...)."""


def model_name() -> str:
    return os.getenv("LLM_MODEL") or DEFAULT_MODEL


def cache_key(model: str, system: str, user: str) -> str:
    payload = json.dumps([model, system, user], ensure_ascii=False)
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()


def _get_client():
    global _client
    if _client is None:
        import anthropic

        if not os.getenv("ANTHROPIC_API_KEY"):
            raise LLMError("ANTHROPIC_API_KEY is not set. Copy .env.example to .env and fill it in.")
        _client = anthropic.Anthropic()
    return _client


def _call_api(model: str, system: str, user: str) -> str:
    import anthropic

    try:
        response = _get_client().messages.create(
            model=model,
            max_tokens=MAX_TOKENS,
            system=system,
            messages=[{"role": "user", "content": user}],
        )
    except anthropic.AuthenticationError as exc:
        raise LLMError("The API key was rejected. Check ANTHROPIC_API_KEY in .env.") from exc
    except anthropic.NotFoundError as exc:
        raise LLMError(f"Model '{model}' was not found. Check LLM_MODEL in .env.") from exc
    except anthropic.RateLimitError as exc:
        raise LLMError("Rate limited by the API. Wait a minute and try again.") from exc
    except anthropic.APIStatusError as exc:
        raise LLMError(f"API error {exc.status_code}: {exc.message}") from exc
    except anthropic.APIConnectionError as exc:
        raise LLMError("Could not reach the API. Check the internet connection.") from exc

    if response.stop_reason == "refusal":
        raise LLMError("The model declined to score this text.")
    return "".join(block.text for block in response.content if block.type == "text")


def call_llm(system: str, user: str, model: str | None = None, use_cache: bool = True) -> str:
    """Return the model's text answer, from the disk cache when possible."""
    model = model or model_name()
    path = CACHE_DIR / f"{cache_key(model, system, user)}.json"
    if use_cache and path.exists():
        return json.loads(path.read_text(encoding="utf-8"))["text"]

    text = _call_api(model, system, user)

    if use_cache:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps({"model": model, "text": text}, ensure_ascii=False), encoding="utf-8")
    return text
