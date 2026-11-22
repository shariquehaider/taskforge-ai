from fastapi import APIRouter, Request, Response
from app.schema.chat import ChatRequest, ChatResponse
from app.db.conversation import get_conversation, create_conversation, add_message
from app.controllers.user import get_user
from app.schema.chat import ChatRequest
from app.llm.provider import ChatMessage

router = APIRouter(prefix="/chat", tags=["Chat"])

@router.post("/")
async def chat(body: ChatRequest, header: Request) -> ChatResponse:
    auth_token = header.state.bearer_token
    user = None
    conversation_id = None

    if not auth_token:
        return Response(
            status_code=401,
            content={"detail": "Missing or invalid Authorization header"},
            headers={"WWW-Authenticate": "Bearer"},
        )

    if auth_token: 
        user = await get_user(auth_token)
        user = user["user"]
        if not user:
            return Response(
                status_code=401,
                content={"detail": "Invalid Authorization header"},
                headers={"WWW-Authenticate": "Bearer"},
            )
    
    if body.conversation_id:
        conversation = await get_conversation(body.conversation_id, user["id"])
        if not conversation:
            return Response(
                status_code=404,
                content={"detail": "Conversation not found"},
            )
        conversation_id = conversation["conversation_id"]
    else:
        conversation_id = await create_conversation(user["id"], body.message)
        conversation = await get_conversation(conversation_id, user["id"])

    await add_message(conversation_id, user["id"], body.message)

    messages = [
        ChatMessage(
            role=msg["role"],
            content=msg["content"],
        )
        for msg in conversation["messages"]
    ]

    messages.append(
        ChatMessage(
            role="user",
            content=body.message,
        )
    )

    return ChatResponse(
        reply="Hello, World!",
        role="assistant"
    )