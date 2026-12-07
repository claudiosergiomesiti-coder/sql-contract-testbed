from sqlalchemy import text
 
from app.database import engine
 
 
def get_permissions(
    page=1,
    size=50,
    search=None,
    sort="id"
):
 
    offset = (page - 1) * size
 
    allowed_sorts = {
        "id": "id",
        "name": "name",
        "created_at": "created_at"
    }
 
    order_by = allowed_sorts.get(
        sort,
        "id"
    )
 
    with engine.connect() as connection:
 
        count_result = connection.execute(
            text("""
                select count(*)
                from permissions
                where
                    (
                        :search is null
                        or name ilike '%' || :search || '%'
                        or description ilike '%' || :search || '%'
                    )
            """),
            {
                "search": search
            }
        )
 
        total = count_result.scalar()
 
        result = connection.execute(
            text(f"""
                select
                    id,
                    name,
                    description,
                    created_at
                from permissions
                where
                    (
                        :search is null
                        or name ilike '%' || :search || '%'
                        or description ilike '%' || :search || '%'
                    )
                order by {order_by}
                limit :size
                offset :offset
            """),
            {
                "search": search,
                "size": size,
                "offset": offset
            }
        )
 
        items = [
            {
                "id": row.id,
                "name": row.name,
                "description": row.description,
                "created_at": row.created_at
            }
            for row in result
        ]
 
        return {
            "page": page,
            "size": size,
            "total": total,
            "items": items
        }