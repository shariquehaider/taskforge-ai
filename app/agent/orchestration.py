from app.llm.provider import ChatMessage, LLMProvider


async def respond(
    provider: LLMProvider,
    conversation: list[ChatMessage],
) -> str:
    """Pass conversation history to the selected LLM provider."""
    return await provider.generate_reply(conversation)
