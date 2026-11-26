CREATE_PROJECT_TOOL = {
    "name": "create_project",
    "description": (
        "Create a new project in TaskForge. "
        "Use this when the user explicitly asks to create, "
        "add, or make a project. Before creating the project, "
        "ensure you know which project it belongs to. "
        "If the project is ambiguous, ask the user to clarify."
    ),
    "parameters": {
        "type": "OBJECT",
        "properties": {
            "name": {
                "type": "STRING",
                "description": "Name of the project"
            },
            "repository_url": {
                "type": "STRING",
                "description": "URL of the repository of the project"
            },
            "project_owner": {
                "type": "STRING",
                "description": "Owner of the project"
            },
            "project_type": {
                "type": "STRING",
                "description": "Type of the project"
            },
            "start_date": {
                "type": "STRING",
                "description": "Start date of the project"
            },
            "end_date": {
                "type": "STRING",
                "description": "End date of the project"
            },
            "status": {
                "type": "STRING",
                "description": "Status of the project"
            },
            "is_private": {
                "type": "BOOLEAN",
                "description": "Whether the project is private"
            },
            "sprint_name_prefix": {
                "type": "STRING",
                "description": "Prefix of the sprint name"
            },
            "sprint_length_days": {
                "type": "INTEGER",
                "description": "Length of the sprint in days"
            }
        }
    }
}