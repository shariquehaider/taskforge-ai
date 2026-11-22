from app.llm.provider import LLMProvider, ChatMessage

async def generate_response(
    provider: LLMProvider,
    conversation: list[ChatMessage],
) -> str:
    return await provider.generate_reply(conversation)