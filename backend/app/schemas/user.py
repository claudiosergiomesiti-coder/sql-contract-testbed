from datetime import datetime

from pydantic import BaseModel

from app.schemas.pagination_base import PaginationMetadata


class RoleNestedResponse(BaseModel):

    name: str | None = None
    description: str | None = None
    created_at: datetime | None = None



class UserPermissionNestedResponse(BaseModel):

    id: int | None = None
    user_id: int | None = None
    permission_id: int | None = None
    created_at: datetime | None = None


class SessionNestedResponse(BaseModel):

    id: int | None = None
    user_id: int | None = None
    session_token: str | None = None
    created_at: datetime | None = None
    expires_at: datetime | None = None


class LoginEventNestedResponse(BaseModel):

    id: int | None = None
    user_id: int | None = None
    event_type: str | None = None
    created_at: datetime | None = None


class MfaMethodNestedResponse(BaseModel):

    id: int | None = None
    user_id: int | None = None
    method_type: str | None = None
    is_enabled: bool | None = None
    created_at: datetime | None = None


class AccessReviewItemNestedResponse(BaseModel):

    id: int | None = None
    campaign_id: int | None = None
    user_id: int | None = None
    review_status: str | None = None
    created_at: datetime | None = None


class SodViolationNestedResponse(BaseModel):

    id: int | None = None
    user_id: int | None = None
    rule_id: int | None = None
    violation_status: str | None = None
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