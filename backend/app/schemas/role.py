from datetime import datetime

from pydantic import BaseModel

from app.schemas.pagination_base import PaginationMetadata



class UserNestedResponse(BaseModel):

    id: int | None = None
    username: str | None = None
    role_id: int | None = None


class RolePermissionNestedResponse(BaseModel):

    id: int | None = None
    role_id: int | None = None
    permission_id: int | None = None
    created_at: datetime | None = None



class RoleResponse(BaseModel):

    id: int
    name: str
    description: str
    created_at: datetime
    users: list[UserNestedResponse] = []
    role_permissions: list[RolePermissionNestedResponse] = []


class RoleCreate(BaseModel):

    name: str
    description: str
    created_at: datetime


class RoleUpdate(BaseModel):

    name: str | None = None
    description: str | None = None
    created_at: datetime | None = None

    class Config:

        from_attributes = True


class PaginatedRoleResponse(
    PaginationMetadata
):

    items: list[RoleResponse]