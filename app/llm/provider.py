from abc import ABC, abstractmethod
from dataclasses import dataclass


@dataclass(frozen=True)
class ChatMessage:
    role: str
    content: str


class LLMProvider(ABC):
    """Interface shared by all LLM providers."""

    @abstractmethod
    async def generate_reply(self, messages: list[ChatMessage]) -> str:
        pass


class StubLLMProvider(LLMProvider):
    """Temporary provider for local development."""

    async def generate_reply(self, messages: list[ChatMessage]) -> str:
        latest_message = next(
            (message.content for message in reversed(messages)
             if message.role == "user"),
            "",
        )

        return (
            f"I'm your TaskForge AI agent. "
            f"You said: {latest_message}. "
            "I'm ready to help with your projects and tasks."
        )


def get_llm_provider() -> LLMProvider:
    return StubLLMProvider()
