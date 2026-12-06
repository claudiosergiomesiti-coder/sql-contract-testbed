from pydantic import BaseModel

class AssetResponse(BaseModel):
    id: int
    asset_name: str
    asset_type: str

    class Config:
        from_attributes = True

class AssetCreate(BaseModel):
    asset_name: str
    asset_type: str

class AssetUpdate(BaseModel):
    asset_name: str | None = None
    asset_type: str | None = None