from datetime import datetime
from pydantic import BaseModel, ConfigDict, Field, field_validator
from app.models import TaskStatus

class TaskCreate(BaseModel):
    title: str = Field(min_length=3, max_length=120)
    description: str | None = None

    @field_validator("title", mode="before")
    @classmethod
    def clean_title(cls, value):
        if isinstance(value, str):
            return value.strip()
        return value


class TaskUpdate(BaseModel):
    title: str | None = Field(default=None, min_length=3, max_length=120)
    description: str | None = None
    status: TaskStatus | None = None

    @field_validator("title", mode="before")
    @classmethod
    def clean_title(cls, value):
        if value is None:
            raise ValueError("O título não pode ser nulo.")

        if isinstance(value, str):
            return value.strip()

        return value


class TaskResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    title: str
    description: str | None
    status: TaskStatus
    created_at: datetime