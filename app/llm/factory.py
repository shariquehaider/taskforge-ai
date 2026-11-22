import os
from app.llm.gemini import GeminiLLMProvider
from app.llm.provider import LLMProvider


def get_llm_provider(provider: str) -> LLMProvider:
    provider_name = os.getenv("LLM_PROVIDER").lower()

    if provider_name == "gemini":
        api_key = os.getenv("GEMINI_API_KEY")
        model = os.getenv("GEMINI_MODEL")
        if not api_key or not model:
            raise ValueError("GEMINI_API_KEY and GEMINI_MODEL must be set")
            
        return GeminiLLMProvider(api_key, model)
    else:
        raise ValueError(f"Unsupported provider: {provider_name}")