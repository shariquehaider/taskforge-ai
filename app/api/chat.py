from fastapi import APIRouter, Request, Response
from uuid import uuid4
from app.schema.chat import ChatRequest, ChatResponse
from app.controllers.chats import get_conversation
from app.controllers.user import get_user

router = APIRouter(prefix="/chat", tags=["Chat"])

@router.post("/")
async def chat(request: ChatRequest, header: Request) -> ChatResponse:
    auth_token = header.state.bearer_token
    user = None

    if not auth_token:
        return Response(
            status_code=401,
            content={"detail": "Missing or invalid Authorization header"},
            headers={"WWW-Authenticate": "Bearer"},
        )

    if auth_token: 
        user = await get_user(auth_token)
        if not user:
            return Response(
                status_code=401,
                content={"detail": "Invalid Authorization header"},
                headers={"WWW-Authenticate": "Bearer"},
            )
    

    if request.conversation_id:
        conversation_id = request.conversation_id
        pass
    else: 
        pass


    return ChatResponse(
        reply="Hello, World!",
        role="assistant"
    )