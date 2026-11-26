from typing import Literal
from pydantic import BaseModel, Field

class CreateProjectInput(BaseModel):
    project_id: str = Field(description="ID of the project in which the task should be created")

    name: str = Field(
        min_length=3,
        max_length=255,
        description="Name of the project")

    repository_url: str = Field(
        description="URL of the repository of the project")

    project_owner: str = Field(
        description="Owner of the project")

    project_type: Literal[
        "DEVELOPMENT",
        "DESIGN",
        "MARKETING",
        "PRODUCT",
        "SALES",
        "SUPPORT",
        "OTHER",
    ] = Field(default="DEVELOPMENT", description="Type of the project")

    start_date: str = Field(
        description="Start date of the project")

    end_date: str = Field(
        description="End date of the project")

    description: str = Field(
        default="",
        max_length=5000,
        description="Detailed description of the task"
    )

    status: Literal[
        "NEW",
        "IN_PROGRESS",
        "COMPLETED",
        "CANCELLED",
    ] = Field(default="NEW", description="Status of the project")

    is_private: bool = Field(default=False, description="Whether the project is private")

    sprint_name_prefix: str = Field(
        default="Sprint",
        description="Prefix of the sprint name")

    sprint_length_days: int = Field(
        default=14,
        description="Length of the sprint in days")

