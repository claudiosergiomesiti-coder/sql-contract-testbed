import sys
from pathlib import Path
 
sys.path.append(
    str(
        Path(__file__).resolve().parent.parent / "backend"
    )
)
 
from sqlalchemy import text
from app.database import engine
 
 
TYPE_MAP = {
    "integer": "int",
    "text": "str",
    "boolean": "bool",
    "timestamp without time zone": "datetime"
}
 
 
TABLE_NAME = "mfa_methods"
CLASS_NAME = "MFAMethodResponse"
 
 
with engine.connect() as connection:
 
    result = connection.execute(
        text("""
            select
                column_name,
                data_type
            from information_schema.columns
            where table_name = :table_name
            order by ordinal_position
        """),
        {
            "table_name": TABLE_NAME
        }
    )
 
    lines = [
        "from datetime import datetime",
        "",
        "from pydantic import BaseModel",
        "",
        "",
        f"class {CLASS_NAME}(BaseModel):",
        ""
    ]
 
    for row in result:
 
        py_type = TYPE_MAP.get(
            row.data_type,
            "str"
        )
 
        lines.append(
            f"    {row.column_name}: {py_type}"
        )
 
    print(
        "\n".join(lines)
    )