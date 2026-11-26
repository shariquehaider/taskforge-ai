from app.tools.project_tool import create_project
from fastapi import HTTPException

TOOLS_REGISTRY = { 
    "create_project": create_project,
}

async def execute_tool(tool_name: str, auth_token: str, data: dict) -> dict:
    tool = TOOLS_REGISTRY[tool_name]

    if tool is None:
        raise HTTPException(status_code=400, detail=f"Tool {tool_name} not found")

    return await tool(auth_token, data)

