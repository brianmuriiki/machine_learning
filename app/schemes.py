from enum import Enum
from pydantic import BaseModel, Field
from typing import Optional

class IssueStatus(str, Enum):
    OPEN = "open"
    IN_PROGRESS = "in_progress"
    CLOSED = "closed"

class IssuePriority(str, Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"

class IssueCreate(BaseModel):
    title: str = Field(..., max_length=100)
    description: Optional[str] = Field(None, max_length=200)
    status: IssueStatus = Field(default=IssueStatus.OPEN)
    priority: IssuePriority = Field(default=IssuePriority.MEDIUM)

class IssueUpdate(BaseModel):
    title: Optional[str] = Field(None, max_length=100)
    description: Optional[str] = Field(None, max_length=200)
    status: Optional[IssueStatus] = None
    priority: Optional[IssuePriority] = None

class IssueOut(BaseModel):
    id: int
    title: str
    description: Optional[str]
    status: IssueStatus
    priority: IssuePriority