from datetime import datetime

from pydantic import BaseModel

from app.schemas.pagination_base import PaginationMetadata


class UserNestedResponse(BaseModel):

    username: str | None = None
    email: str | None = None
    role_id: int | None = None
    created_at: datetime | None = None



class MfaMethodResponse(BaseModel):

    id: int
    user_id: int
    method_type: str
    is_enabled: bool
    created_at: datetime
    user: UserNestedResponse | None = None
    users_username: str | None = None
    users_email: str | None = None
    users_role_id: int | None = None
    users_created_at: datetime | None = None


class MfaMethodCreate(BaseModel):

    user_id: int
    method_type: str
    is_enabled: bool
    created_at: datetime


class MfaMethodUpdate(BaseModel):

    user_id: int | None = None
    method_type: str | None = None
    is_enabled: bool | None = None
    created_at: datetime | None = None

    class Config:

        from_attributes = True


class PaginatedMfaMethodResponse(
    PaginationMetadata
):

    items: list[MfaMethodResponse]