from abc import ABC, abstractmethod
from dataclasses import dataclass


@dataclass
class ChatMessage:
    role: str
    content: str


class LLMProvider(ABC):

    @abstractmethod
    async def generate_reply(
        self,
        messages: list[ChatMessage],
    ) -> str:
        pass