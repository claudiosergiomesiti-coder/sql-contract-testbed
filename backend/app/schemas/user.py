from datetime import datetime

from pydantic import BaseModel

from app.schemas.pagination_base import PaginationMetadata


class RoleNestedResponse(BaseModel):

    name: str | None = None
    description: str | None = None
    created_at: datetime | None = None



class UserResponse(BaseModel):

    id: int
    username: str
    email: str
    role_id: int
    created_at: datetime
    role: RoleNestedResponse | None = None
    user_permissions: list[UserPermissionNestedResponse] = []
    sessions: list[SessionNestedResponse] = []
    login_events: list[LoginEventNestedResponse] = []
    mfa_methods: list[MfaMethodNestedResponse] = []
    access_review_items: list[AccessReviewItemNestedResponse] = []
    sod_violations: list[SodViolationNestedResponse] = []


class UserCreate(BaseModel):

    username: str
    email: str
    role_id: int
    created_at: datetime


class UserUpdate(BaseModel):

    username: str | None = None
    email: str | None = None
    role_id: int | None = None
    created_at: datetime | None = None

    class Config:

        from_attributes = True


class PaginatedUserResponse(
    PaginationMetadata
):

    items: list[UserResponse]