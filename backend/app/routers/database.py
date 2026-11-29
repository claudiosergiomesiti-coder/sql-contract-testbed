from fastapi import APIRouter
 
from sqlalchemy import text
 
from app.database import engine
 
router = APIRouter(
    prefix="/database",
    tags=["database"]
)
 
 
@router.get("/")
def database_status():
 
    try:
 
        connection = engine.connect()
 
        result = connection.execute(
            text("select current_database();")
        )
 
        database_name = result.scalar()
 
        connection.close()
 
        return {
            "database": "connected",
            "name": database_name
        }
 
    except Exception as ex:
 
        return {
            "database": "error",
            "message": str(ex)
        }