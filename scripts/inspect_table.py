import sys
from pathlib import Path
 
sys.path.append(
    str(
        Path(__file__).resolve().parent.parent / "backend"
    )
)
 
from sqlalchemy import text
from app.database import engine
 
TABLE_NAME = "mfa_methods"
 
with engine.connect() as connection:
 
    result = connection.execute(
        text("""
            select
                column_name,
                data_type,
                is_nullable
            from information_schema.columns
            where table_name = :table_name
            order by ordinal_position
        """),
        {
            "table_name": TABLE_NAME
        }
    )
 
    for row in result:
        print(
            f"{row.column_name:20}"
            f"{row.data_type:30}"
            f"{row.is_nullable}"
        )