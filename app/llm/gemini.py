from google import genai
from google.genai import types

from app.llm.provider import LLMProvider, ChatMessage


class GeminiLLMProvider(LLMProvider):
    def __init__(self, api_key: str, model: str):
        self.model = model
        self.client = genai.Client(api_key=api_key)
    
    async def generate_reply(self, messages: list[ChatMessage]) -> str:
        system_instructions = []
        contents = []

        for message in messages:
            if message.role == "system":
                system_instructions.append(message.content)
                continue

            role = ("model" if message.role == "assistant" else "user")

            contents.append(types.Content(role=role, 
                    parts=[
                        types.Part.from_text(
                            text=message.content
                        )
                    ]))

        config = types.GenerateContentConfig(
            system_instruction="\n\n".join(system_instructions)
            if system_instructions else None,
            temperature=0.7,
            max_output_tokens=2048,
        )

        response = await self.client.aio.models.generate_content(
            model=self.model,
            contents=contents,
            config=config,
        )

        if not response.text:
            raise RuntimeError(
                "Gemini returned an empty response"
            )

        return response.text