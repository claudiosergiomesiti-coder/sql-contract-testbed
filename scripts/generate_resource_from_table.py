import sys
import re
from pathlib import Path
 
sys.path.append(
    str(
        Path(__file__).resolve().parent.parent
        / "backend"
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

ALLOWED_RESPONSE_FIELDS = {
    "users": {
        "id",
        "username",
        "email",
        "role_id",
        "created_at",
    },
    "roles": {
        "id",
        "name",
        "description",
        "created_at",
    }
}

ALLOWED_NESTED_FIELDS = {
    "users_api299_test": {
        "id",
        "username",
        "role_id",
    },
    "role_permissions": {
        "id",
        "role_id",
        "permission_id",
        "created_at",
    },
    "sessions": {
        "id",
        "user_id",
        "created_at",
        "expires_at",
    },
    "user_permissions": {
        "id",
        "user_id",
        "permission_id",
        "created_at",
    },
    "login_events": {
        "id",
        "user_id",
        "event_type",
        "created_at",
    },
    "mfa_methods": {
        "id",
        "user_id",
        "method_type",
        "is_enabled",
        "created_at",
    },
    "access_review_items": {
        "id",
        "campaign_id",
        "user_id",
        "review_status",
        "created_at",
    },
    "sod_violations": {
        "id",
        "user_id",
        "rule_id",
        "violation_status",
        "created_at",
    },
}

 
if len(sys.argv) != 3:
 
    print(
        "Uso: python generate_resource_from_table.py table_name EntityName"
    )
 
    sys.exit(1)
 
 
table_name = sys.argv[1]
entity_name = sys.argv[2]
 
if table_name not in ALLOWED_RESPONSE_FIELDS:
 
    print()
    print(
        f"ERROR: La tabla '{table_name}' "
        "no tiene campos de respuesta autorizados."
    )
 
    print(
        "Generacion cancelada por seguridad."
    )
 
    sys.exit(1) 
 
schema_file_name = re.sub(
    r"(?<!^)(?=[A-Z])",
    "_",
    entity_name
).lower()
 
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
            "table_name": table_name
        }
    )
 
    columns = list(result)

    fk_result = connection.execute(
    text("""
        SELECT
            kcu.column_name,
            ccu.table_name AS foreign_table_name,
            ccu.column_name AS foreign_column_name
        FROM information_schema.table_constraints tc
        JOIN information_schema.key_column_usage kcu
            ON tc.constraint_name = kcu.constraint_name
        JOIN information_schema.constraint_column_usage ccu
            ON ccu.constraint_name = tc.constraint_name
        WHERE
            tc.constraint_type = 'FOREIGN KEY'
            AND tc.table_name = :table_name
    """),
    {
        "table_name": table_name
    }
)

    foreign_keys = list(fk_result)

    child_relationship_metadata = []

    child_relationships_result = connection.execute(
            text("""
                SELECT
                tc.table_name,
                kcu.column_name
            FROM information_schema.table_constraints tc
            JOIN information_schema.key_column_usage kcu
                ON tc.constraint_name = kcu.constraint_name
            JOIN information_schema.constraint_column_usage ccu
                ON tc.constraint_name = ccu.constraint_name
            WHERE
                tc.constraint_type = 'FOREIGN KEY'
                AND ccu.table_name = :table_name
        """),
        {
            "table_name": table_name
        }
    )

    for row in child_relationships_result:

        child_relationship_metadata.append(
            {
                "parent_table": table_name,
                "child_table": row.table_name,
                "fk_column": row.column_name
            }
        )    

    print()
    print("FOREIGN KEYS")
    print(foreign_keys)

    
    related_columns_metadata = []

    for fk in foreign_keys:

        related_columns_result = connection.execute(
            text("""
                SELECT
                    column_name,
                    data_type
                FROM information_schema.columns
                WHERE table_name = :table_name
                ORDER BY ordinal_position
            """),
            {
                "table_name": fk.foreign_table_name
            }
        )

        related_columns = [
            {
                "name": row.column_name,
                "type": row.data_type
            }
            for row in related_columns_result
        ]

        related_columns_metadata.append(
            {
                "table": fk.foreign_table_name,
                "columns": related_columns
            }
        )

relationship_metadata = []
 
for fk in foreign_keys:
 
    relationship_metadata.append(
        {
            "column":
                fk.column_name,
 
            "references_table":
                fk.foreign_table_name,
 
            "references_column":
                fk.foreign_column_name,
 
            "relationship_type":
                "many_to_one"
        }
    )
 
print()
print("RELATED COLUMNS")
print(related_columns_metadata)
 
print()
print("RELATIONSHIPS")
print(relationship_metadata)

inverse_relationship_metadata = []

for relationship in relationship_metadata:
 
    inverse_relationship_metadata.append(
        {
            "parent_table":
                relationship[
                    "references_table"
                ],
 
            "child_table":
                table_name,
 
            "fk_column":
                relationship[
                    "column"
                ]
        }
    )

print()
print("INVERSE RELATIONSHIPS")
print(
    inverse_relationship_metadata
)


print()
print("CHILD RELATIONSHIPS")
print(child_relationship_metadata)

child_collection_queries = []

for child_relationship in (
    child_relationship_metadata
):

    child_table = child_relationship["child_table"]

    if child_table not in ALLOWED_NESTED_FIELDS:
        continue

    child_collection_queries.append(

        {
            "child_table":
                child_relationship[
                    "child_table"
                ],
 
            "fk_column":
                child_relationship[
                    "fk_column"
                ],
 
            "query":
                f"select * "
                f"from "
                f"{child_relationship['child_table']} "
                f"where "
                f"{child_relationship['fk_column']} "
                f"= :id"
        }
    )

print()
print("CHILD COLLECTION QUERIES")
print(
    child_collection_queries
)

child_collection_builder_lines = []

for child_query in (
    child_collection_queries
):
 
    child_collection_builder_lines.append(
        f'item["{child_query["child_table"]}"] = []'
    )
print()
print("CHILD COLLECTION BUILDER")
print(
    "\n".join(
        child_collection_builder_lines
    )
)
child_collection_load_lines = []
 
for child_query in child_collection_queries:
 
    child_table = child_query["child_table"]
    fk_column = child_query["fk_column"]
 
    child_collection_load_lines.append(
        f"result_{child_table} = connection.execute("
    )
 
    child_collection_load_lines.append(
        f'    text("select * from {child_table} '
        f'where {fk_column} = :id"),'
    )
 
    child_collection_load_lines.append(
        '    {"id": item["id"]}'
    )
 
    child_collection_load_lines.append(
        ")"
    )
 
    child_collection_load_lines.append(
        f'item["{child_table}"] = ['
    )
 
    child_collection_load_lines.append(
        "    dict(row._mapping)"
    )
 
    child_collection_load_lines.append(
        f"    for row in result_{child_table}"
    )
 
    child_collection_load_lines.append(
        "]"
    )
 
    child_collection_load_lines.append(
        ""
    )        
  
print()
print("CHILD COLLECTION LOAD")
print(
    "\n".join(
        child_collection_load_lines
    )
)


nested_relationship_metadata = []
 
for relationship in relationship_metadata:
 
    relationship_name = relationship[
        "references_table"
    ]
 
    if relationship_name.endswith("s"):
 
        relationship_name = (
            relationship_name[:-1]
        )
 
    related_table_columns = []
 
    for table_metadata in related_columns_metadata:
 
        if (
            table_metadata["table"]
            != relationship["references_table"]
        ):
            continue
 
        for column_metadata in table_metadata["columns"]:
 
            column_name = column_metadata["name"]
 
            if column_name == "id":
                continue
 
            related_table_columns.append(
                {
                    "name": column_name,
                    "type": column_metadata["type"]
    }
)


 
    nested_relationship_metadata.append(
        {
            "relationship_name":
                relationship_name,
 
            "table":
                relationship["references_table"],
 
            "columns":
                related_table_columns
        }
    )
 
print()
print("NESTED RELATIONSHIPS")
print(nested_relationship_metadata)

nested_object_builder_lines = []
 
for nested_relationship in nested_relationship_metadata:
 
    relationship_name = (
        nested_relationship[
            "relationship_name"
        ]
    )
 
    nested_object_builder_lines.append(
        f'"{relationship_name}": {{'
    )
 
    for column_metadata in (
        nested_relationship["columns"]
    ):
 
        column_name = (
            column_metadata["name"]
        )
 
        nested_object_builder_lines.append(
            f'    "{column_name}": item.get('
            f'"{nested_relationship["table"]}_{column_name}"'
            f'),'
        )
 
    nested_object_builder_lines.append(
        "}"
    )
 
print()
print("NESTED OBJECT BUILDER")
print(
    "\n".join(
        nested_object_builder_lines
    )
)

nested_service_builder_lines = []

runtime_cleanup_lines = []

for nested_relationship in nested_relationship_metadata:

    table_name_fk = (
        nested_relationship["table"]
    )

    for column_metadata in (
        nested_relationship["columns"]
    ):

        column_name = (
            column_metadata["name"]
        )

        runtime_cleanup_lines.append(
            f'item.pop('
            f'"{table_name_fk}_{column_name}", '
            f'None)'
        )

print()
print("RUNTIME CLEANUP")
print(
    "\n".join(
        runtime_cleanup_lines
    )
)

for nested_relationship in nested_relationship_metadata:
 
    relationship_name = (
        nested_relationship[
            "relationship_name"
        ]
    )
 
    nested_service_builder_lines.append(
        f'item["{relationship_name}"] = {{'
    )

    for column_metadata in (
        nested_relationship["columns"]
    ):

        column_name = (
            column_metadata["name"]
        )

        nested_service_builder_lines.append(
            f'    "{column_name}": '
            f'item.get('
            f'"{nested_relationship["table"]}_{column_name}"'
            f'),'
        )

    nested_service_builder_lines.append(
        "}"
    )

print()
print("NESTED SERVICE BUILDER")
print(
    "\n".join(
        nested_service_builder_lines
    )
)

nested_service_builder_text = "\n".join(
    nested_service_builder_lines
)

nested_service_builder_service_lines = (
    nested_service_builder_text.split("\n")
)

print()
print("NESTED SERVICE LINES")
print(
    nested_service_builder_service_lines
)

print()
print("NESTED SERVICE BUILDER TEXT")
print(nested_service_builder_text)

collection_nested_schema_lines = []
 
column_type_mapping = {
    "integer": "int",
    "bigint": "int",
    "smallint": "int",
    "text": "str",
    "character varying": "str",
    "boolean": "bool",
    "timestamp without time zone": "datetime",
    "timestamp with time zone": "datetime",
    "date": "date",
    "numeric": "float",
    "double precision": "float",
    "real": "float",
    "uuid": "UUID",
}
SENSITIVE_NESTED_FIELDS = {
    "session_token",
    "password",
    "password_hash",
    "access_token",
    "refresh_token",
    "api_key",
    "secret_key",
    "mfa_secret",
    "recovery_codes",
}
 
with engine.connect() as connection:
 
    for child_relationship in child_relationship_metadata:
 
        child_table = child_relationship["child_table"]
 
        base_name = child_table[:-1]
 
        class_name = (
            "".join(
                part.capitalize()
                for part in base_name.split("_")
            )
            + "NestedResponse"
        )
 
        columns_result = connection.execute(
            text("""
                SELECT
                    column_name,
                    data_type
                FROM information_schema.columns
                WHERE table_schema = 'public'
                  AND table_name = :table_name
                ORDER BY ordinal_position
            """),
            {
                "table_name": child_table
            }
        )
 
        child_columns = list(columns_result)

        if child_table not in ALLOWED_NESTED_FIELDS:

            print()
            print(
                f"API299 WARNING: La tabla '{child_table}' "
                "no tiene campos anidados autorizados."
            )

            continue

        collection_nested_schema_lines.append(
            f"class {class_name}(BaseModel):"
        )
 
        collection_nested_schema_lines.append(
            ""
        )
 

        for column in child_columns:
 
            column_name = column.column_name
            data_type = column.data_type
 
            if column_name in SENSITIVE_NESTED_FIELDS: 
                continue
 
            if child_table in ALLOWED_NESTED_FIELDS:
                if column_name not in ALLOWED_NESTED_FIELDS[child_table]:
                    continue

            python_type = column_type_mapping.get(
                data_type,
                "str"
            )
        
 
            collection_nested_schema_lines.append(
                f"    {column_name}: "
                f"{python_type} | None = None"
            )
 
        collection_nested_schema_lines.append(
            ""
        )
 
        collection_nested_schema_lines.append(
            ""
        )


print()
print("COLLECTION NESTED SCHEMA")
print(
    "\n".join(
        collection_nested_schema_lines
    )
)

collection_relationship_lines = []

for child_relationship in (
    child_relationship_metadata
):
 
    child_table = child_relationship["child_table"]

    if child_table not in ALLOWED_NESTED_FIELDS:
        continue

    base_name = child_table[:-1]

    class_name = (
        "".join(
            part.capitalize()
            for part in base_name.split("_")
        )
        + "NestedResponse"
    )
 
    
    collection_relationship_lines.append(
        f'{child_relationship["child_table"]}: '
        f'list[{class_name}] = []'
    )

print()
print("COLLECTION RELATIONSHIPS")
print(
    "\n".join(
        collection_relationship_lines
    )
)

nested_schema_lines = []

for nested_relationship in nested_relationship_metadata:
 
    class_name = (
        nested_relationship["relationship_name"]
        .capitalize()
        + "NestedResponse"
    )
 
    nested_schema_lines.append(
        f"class {class_name}(BaseModel):"
    )
 
    nested_schema_lines.append("")

    for column_metadata in nested_relationship["columns"]:
 
        column_name = column_metadata["name"]
 
        column_type = column_metadata["type"]
 
        py_type = TYPE_MAP.get(
            column_type,
            "str"
        )
 
        nested_schema_lines.append(
            f"    {column_name}: {py_type} | None = None"
        )       
                

    nested_schema_lines.append("")
    nested_schema_lines.append("")

print()
print("NESTED SCHEMA")
print("\n".join(nested_schema_lines))


related_select_columns = []
 
for table_metadata in related_columns_metadata:
 
    table_name_fk = table_metadata["table"]

    for column_metadata in table_metadata["columns"]:
 
        column_name = column_metadata["name"]
    
 
        if column_name == "id":
            continue
 
        related_select_columns.append(
            f"{table_name_fk}.{column_name} "
            f"AS {table_name_fk}_{column_name}"
        )
 
print()
print("RELATED SELECT COLUMNS")
print(related_select_columns)

related_select_sql = ",\n    ".join(
    related_select_columns
)
 
print()
print("RELATED SELECT SQL")
print(related_select_sql)

join_clauses = []
 
for relationship in relationship_metadata:
 
    join_clauses.append(
        f"""
LEFT JOIN {relationship['references_table']}
    ON {table_name}.{relationship['column']}
    =
    {relationship['references_table']}.{relationship['references_column']}
"""
    )
 
print()
print("JOIN CLAUSES")
 
for join_clause in join_clauses:
    print(join_clause)
 
join_sql = "\n".join(
    join_clauses
)

if related_select_sql.strip():
    select_columns_sql = f"{table_name}.*,\n    {related_select_sql}"
else:
    select_columns_sql = f"{table_name}.*"
 
select_with_relationships_sql = f"""
SELECT
    {select_columns_sql}
FROM {table_name}
 
{join_sql}
"""
 
print()
print("SELECT WITH RELATIONSHIPS")
print(select_with_relationships_sql)

join_sql_path = Path(
    "backend/generated_select_with_relationships.sql"
)
 
join_sql_path.write_text(
    select_with_relationships_sql,
    encoding="utf-8"
)
 
print()
print("JOIN SQL")
print(join_sql)
 
relationship_path = (
    Path("backend/generated_relationships.txt")
)

print()
print("JOIN SQL")
print(join_sql)
 
relationship_path = (
    Path("backend/generated_relationships.txt")
)

 
relationship_path.write_text(
    str(relationship_metadata),
    encoding="utf-8"
)

sortable_columns = []
 
for column in columns:
 
    sortable_columns.append(
        column.column_name
    )
 
print()
print("SORTABLE COLUMNS")
print(sortable_columns)

allowed_sorts_lines = []
 
for column in sortable_columns:
 
    allowed_sorts_lines.append(
        f'        "{column}": "{column}"'
    )
 
allowed_sorts_text = ",\n".join(
    allowed_sorts_lines
)

search_columns = []
 
for column in columns:
 
    if column.data_type in [
        "text",
        "character varying"
    ]:
 
        search_columns.append(
            column.column_name
        )
 
print()
print("SEARCH COLUMNS")
print(search_columns)

search_columns = []
 
for column in columns:
 
    if column.data_type in [
        "text",
        "character varying"
    ]:
 
        search_columns.append(
            column.column_name
        )
print()
print("SEARCHABLE COLUMNS")
print(search_columns)
 
#
# SCHEMA
#
 
schema_lines = [
    "from datetime import datetime",
    "",
    "from pydantic import BaseModel",
    "",
    "from app.schemas.pagination_base import PaginationMetadata",
    "",
    "",
    *nested_schema_lines,
    "",
    *collection_nested_schema_lines,
    "",
    f"class {entity_name}Response(BaseModel):",
    ""
]

for column in columns:
 
    if table_name in ALLOWED_RESPONSE_FIELDS:
 
        if column.column_name not in ALLOWED_RESPONSE_FIELDS[table_name]:
            continue
 
    schema_lines.append(
        f"    {column.column_name}: "
        f"{TYPE_MAP.get(column.data_type, 'str')}"
    )



for nested_relationship in nested_relationship_metadata:
 
    class_name = (
        nested_relationship["relationship_name"]
        .capitalize()
        + "NestedResponse"
    )
 
    schema_lines.append(
        f"    {nested_relationship['relationship_name']}: "
        f"{class_name} | None = None"
    )

for collection_relationship in (
    collection_relationship_lines
):
 
    schema_lines.append(
        f"    {collection_relationship}"
    )

schema_lines.extend(
    [
        "",
        "",
        f"class {entity_name}Create(BaseModel):",
        ""
    ]
)
 
for column in columns:
 
    if column.column_name == "id":
        continue
 
    py_type = TYPE_MAP.get(
        column.data_type,
        "str"
    )
 
    schema_lines.append(
        f"    {column.column_name}: {py_type}"
    )
 
schema_lines.extend(
    [
        "",
        "",
        f"class {entity_name}Update(BaseModel):",
        ""
    ]
)
 
for column in columns:
 
    if column.column_name == "id":
        continue
 
    py_type = TYPE_MAP.get(
        column.data_type,
        "str"
    )
 
    schema_lines.append(
        f"    {column.column_name}: {py_type} | None = None"
    )
 
 
schema_lines.extend(
    [
        "",
        "    class Config:",
        "",
        "        from_attributes = True",
        "",
        "",
        f"class Paginated{entity_name}Response(",
        "    PaginationMetadata",
        "):",
        "",
        f"    items: list[{entity_name}Response]"
    ]
)
 
schema_path = (
    Path("backend/app/schemas")
    / f"{schema_file_name}.py"
)
 
schema_path.write_text(
    "\n".join(schema_lines),
    encoding="utf-8"
)
 
#
# SERVICE
#
 
non_id_columns = []
 
for column in columns:
 
    if column.column_name != "id":
 
        non_id_columns.append(
            column.column_name
        )

insert_columns = ",\n        ".join(
    non_id_columns
)
 
insert_values = ",\n        ".join(
    [
        f":{column}"
        for column in non_id_columns
    ]
)
 
update_set = ",\n        ".join(
    [
        f"{column} = :{column}"
        for column in non_id_columns
    ]
)

select_by_id_sql = f"""
{select_with_relationships_sql}
where {table_name}.id = :id
"""

 
insert_sql = f"""
insert into {table_name}
(
        {insert_columns}
)
values
(
        {insert_values}
)
returning id
"""
 
update_sql = f"""
update {table_name}
set
        {update_set}
where id = :id
"""
 
delete_sql = f"""
delete from {table_name}
where id = :id
"""
print()
print("SELECT BY ID")
print(select_by_id_sql)
 
print()
print("INSERT SQL")
print(insert_sql)
 
print()
print("UPDATE SQL")
print(update_sql)
 
print()
print("DELETE SQL")
print(delete_sql)

print()
print("INSERT COLUMNS")
print(insert_columns)
 
print()
print("UPDATE SET")
print(update_set)

service_lines = []
 
service_lines.extend(
    [
        "from sqlalchemy import text",
        "",
        "from app.database import engine",
        "",
        "",
        "allowed_sorts = {"
    ]
)
 
for column in sortable_columns:
 
    service_lines.append(
        f'    "{column}": "{column}",'
    )
 
service_lines.extend(
    [
        "}",
        "",
        "",
        f"def get_{table_name}(",
        "    page=1,",
        "    size=50,",
        "    search=None,",
        '    sort="id"',
        "):",
        "",
        "    offset = (page - 1) * size",
        "",
        '    order_by = allowed_sorts.get(sort, "id")',
        "",
        "    with engine.connect() as connection:",
        "",
        "        count_result = connection.execute(",
        f'            text("select count(*) from {table_name}")',
        "        )",
        "",
        "        total = count_result.scalar()",
        "",
        "        result = connection.execute(",
        "            text(",
        f'                f"""{select_with_relationships_sql}'
        f'order by {{order_by}} '
        f'limit :size '
        f'offset :offset'
        f'"""',
        "            ),",
        '            {"size": size, "offset": offset}',
        "        )",
        "",
        "        items = []",
        "",
        "        for row in result:",
        "",
        "            item = dict(row._mapping)",
        "",
                *[
                    f"            {line}"
                    for line in nested_service_builder_service_lines
                ],
        "",
       
                *[
                    f"            {line}"
                    for line in child_collection_builder_lines
                ],
        "",
                *[
                    f"            {line}"
                    for line in child_collection_load_lines
                ],
        "",
                *[
                    f"            {line}"
                    for line in runtime_cleanup_lines
                ],
         
        "",

        "            items.append(item)",

        "        return {",
        '            "page": page,',
        '            "size": size,',
        '            "total": total,',
        '            "items": items',
        "        }",
        "",
        "",
        f"def get_{table_name[:-1]}_by_id(",
        "    item_id",
        "):",
        "",
        "    with engine.connect() as connection:",
        "",
        "        result = connection.execute(",
        "            text(",
        f'                """{select_by_id_sql}"""',
        "            ),",
        '            {"id": item_id}',
        "        )",
        "",
        "        row = result.first()",
        "",
        "        if row:",

        "            item = dict(row._mapping)",
        "",
        *[
            f"            {line}"
            for line in nested_service_builder_service_lines
        ],
        "",
        *[
            f"            {line}"
            for line in child_collection_builder_lines
        ],
        "",
        *[
            f"            {line}"
            for line in child_collection_load_lines
        ],
        "",
        *[
            f"            {line}"
            for line in runtime_cleanup_lines
        ],
        "",
        "            return item",
        
        "        return None",
        "",
        f"def delete_{table_name[:-1]}(",
        "    item_id",
        "):",
        "",
        "    with engine.connect() as connection:",
        "",
        "        connection.execute(",
        "            text(",
        f'                """{delete_sql}"""',
        "            ),",
        '            {"id": item_id}',
        "        )",
        "",
        "        connection.commit()",
        "",
        '        return {"deleted": True, "id": item_id}',
        
        "",
 
        "",
        "",
        f"def update_{table_name[:-1]}(",
        "    item_id,",
        "    data",
        "):",
        "",
        '    data["id"] = item_id',
        "",
        "    with engine.connect() as connection:",
        "",
        "        connection.execute(",
        "            text(",
        f'                """{update_sql}"""',
        "            ),",
        "            data",
        "        )",
        "",
        "        connection.commit()",
        "",
        '        return {"updated": True, "id": item_id}',
        ""
    ]
)
 
service_content = "\n".join(
    service_lines
)

service_path = (
    Path("backend/app/services")
    / f"{schema_file_name}_service.py"
)
 
service_path.write_text(
    service_content.strip(),
    encoding="utf-8"
)
 
#
# ROUTER
#
 
router_content = f'''
from fastapi import APIRouter
from fastapi import Query
from fastapi import HTTPException
 
from app.schemas.{schema_file_name} import (
    {entity_name}Response,
    Paginated{entity_name}Response
)
 
from app.services.{schema_file_name}_service import (
    get_{table_name},
    get_{table_name[:-1]}_by_id
)
 
router = APIRouter(
    prefix="/{table_name}",
    tags=["{table_name}"]
)
 
 
@router.get(
    "/",
    response_model=Paginated{entity_name}Response
)
def get_all(
    page: int = Query(1, ge=1),
    size: int = Query(50, ge=1, le=100),
    search: str | None = None,
    sort: str = "id"
):
 
    return get_{table_name}(
        page=page,
        size=size,
        search=search,
        sort=sort
    )
 
 
@router.get(
    "/{{item_id}}",
    response_model={entity_name}Response
)
def get_by_id(item_id: int):
 
    item = get_{table_name[:-1]}_by_id(item_id)
 
    if item is None:
        raise HTTPException(
            status_code=404,
            detail="Resource not found"
        )
 
    return item
'''


 
router_path = (
    Path("backend/app/routers")
    / f"{table_name}.py"
)
 
router_path.write_text(
    router_content.strip(),
    encoding="utf-8"
)

print()
print("ADD TO MAIN.PY")
print()
 
import_line = f"    {table_name},"
 
router_line = (
    f"app.include_router({table_name}.router)"
)
 
print(import_line)
print(router_line)
 
registration_path = Path(
    "backend/generated_router_registration.txt"
)
 
registration_path.write_text(
    (
        f"IMPORT:\n"
        f"{import_line}\n\n"
        f"ROUTER:\n"
        f"{router_line}\n"
    ),
    encoding="utf-8"
)
 
print()
print(
    f"Registration file: {registration_path}"
)
 
print()
print("GENERATED:")
print(schema_path)
print(service_path)
print(router_path)