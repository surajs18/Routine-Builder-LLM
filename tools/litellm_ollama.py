"""
Strict Type-Safe LiteLLM Integration
Pylance & mypy clean
Supports:
- Ollama (local)
- Google Generative AI (Gemini)
- Generic LiteLLM providers
"""

import os
from typing import Any, Optional, cast

import litellm
from litellm.types.utils import ModelResponse
from .config import get_config


# -------------------------------------------------------------------
# Safe Response Extraction
# -------------------------------------------------------------------

def _extract_content(response: Any) -> str:
    """
    Extracts text safely from LiteLLM response.
    Always returns a strict `str`.
    """

    try:
        model_response = cast(ModelResponse, response)

        if not model_response.choices:
            return "Error: No choices returned from model"

        choice = model_response.choices[0]
        message = getattr(choice, "message", None)
        if message is None:
            return "Error: No message in response"

        content = getattr(message, "content", None)
        if content is None:
            return ""

        return str(content)

    except Exception:
        return "Error: Unexpected response format"


# -------------------------------------------------------------------
# Ollama Integration
# -------------------------------------------------------------------

def query_ollama(
    prompt: str,
    model: Optional[str] = None,
    temperature: Optional[float] = None,
    max_tokens: Optional[int] = None,
    api_base: Optional[str] = None,
) -> str:
    """
    Query a local Ollama model via LiteLLM.
    Requires:
        - Ollama running locally
        - Model pulled: `ollama pull <model>`
    
    Configuration is loaded from config.json.
    Parameters can override config values.
    """

    if not prompt:
        return "Error: Prompt cannot be empty"

    # Load defaults from config
    config = get_config()
    ollama_config = config.get_ollama_config()
    
    model = model or ollama_config.get("model", "mistral")
    temperature = temperature if temperature is not None else ollama_config.get("temperature", 0.7)
    max_tokens = max_tokens or ollama_config.get("max_tokens", 1024)
    api_base = api_base or ollama_config.get("api_base", "http://localhost:11434")

    try:
        response = litellm.completion(
            model=f"ollama/{model}",
            messages=[{"role": "user", "content": prompt}],
            api_base=api_base,
            temperature=temperature,
            max_tokens=max_tokens,
            stream=False,  # Critical for type safety
        )

        return _extract_content(response)

    except Exception as e:
        error_str = str(e).lower()

        if "connection" in error_str or "refused" in error_str:
            return f"Connection Error: Ensure Ollama is running at {api_base}"
        elif "not found" in error_str:
            return f"Model Error: Run `ollama pull {model}`"
        elif "timeout" in error_str:
            return "Timeout Error: Ollama server took too long"
        else:
            return f"Ollama Error: {str(e)}"


# -------------------------------------------------------------------
# Google Generative AI (Gemini)
# -------------------------------------------------------------------

def query_google_generative_ai(
    prompt: str,
    model: Optional[str] = None,
    temperature: Optional[float] = None,
    max_tokens: Optional[int] = None,
) -> str:
    """
    Query Google Generative AI via LiteLLM.
    Requires:
        - api_key set in config.json
        - google_generative_ai.enabled = true in config.json
    
    Configuration is loaded from config.json.
    Parameters can override config values.
    """

    # Load defaults from config
    config = get_config()
    google_config = config.get_google_config()
    
    if not google_config.get("enabled", False):
        return "Error: Google Generative AI is not enabled in config.json"
    
    api_key = google_config.get("api_key", "")
    if not api_key:
        return "Error: google_generative_ai.api_key not set in config.json"

    if not prompt:
        return "Error: Prompt cannot be empty"

    model = model or google_config.get("model", "gemini-pro")
    temperature = temperature if temperature is not None else google_config.get("temperature", 0.7)
    max_tokens = max_tokens or google_config.get("max_tokens", 1024)

    try:
        response = litellm.completion(
            model=f"google/{model}",
            messages=[{"role": "user", "content": prompt}],
            api_key=api_key,
            temperature=temperature,
            max_tokens=max_tokens,
            stream=False,
        )

        return _extract_content(response)

    except Exception as e:
        error_str = str(e).lower()

        if "authentication" in error_str:
            return "Authentication Error: Invalid api_key in config.json"
        elif "rate limit" in error_str:
            return "Rate Limit Error: API quota exceeded"
        elif "timeout" in error_str:
            return "Timeout Error: Google API took too long"
        elif "not found" in error_str:
            return f"Model Error: '{model}' not available"
        else:
            return f"Google API Error: {str(e)}"


# -------------------------------------------------------------------
# Generic Provider Wrapper
# -------------------------------------------------------------------

def query_model(
    provider_model: str,
    prompt: str,
    temperature: Optional[float] = None,
    max_tokens: Optional[int] = None,
    api_base: Optional[str] = None,
) -> str:
    """
    Generic LiteLLM wrapper with config support.

    Example values:
        "ollama/mistral"
        "google/gemini-pro"
        "openai/gpt-4o"
        "anthropic/claude-3-sonnet"
    
    Configuration is loaded from config.json.
    Parameters can override config values.
    """

    if not prompt:
        return "Error: Prompt cannot be empty"

    # Load defaults from config if not provided
    config = get_config()
    temperature = temperature if temperature is not None else config.get("ollama.temperature", 0.7)
    max_tokens = max_tokens or config.get("ollama.max_tokens", 1024)
    api_base = api_base or config.get("ollama.api_base")

    try:
        response = litellm.completion(
            model=provider_model,
            messages=[{"role": "user", "content": prompt}],
            temperature=temperature,
            max_tokens=max_tokens,
            api_base=api_base,
            stream=False,
        )

        return _extract_content(response)

    except Exception as e:
        return f"{provider_model} Error: {str(e)}"


# -------------------------------------------------------------------
# CLI Test
# -------------------------------------------------------------------

if __name__ == "__main__":
    print("LiteLLM Multi-Provider Test\n")

    print("Testing Ollama...\n")
    print(query_ollama("Explain quantum computing simply."))

    print("\nTesting Google Gemini...\n")
    print(query_google_generative_ai("Explain quantum computing simply."))
