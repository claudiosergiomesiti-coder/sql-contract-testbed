from pydantic import BaseModel


class SessionResponse(BaseModel):

    id: int
    session_token: str
    user_id: int

    class Config:

        from_attributes = True