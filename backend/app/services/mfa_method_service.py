from sqlalchemy import text
 
from app.database import engine
 
 
def get_mfa_methods(
    page=1,
    size=50,
    search=None,
    sort="id"
):
 
    offset = (page - 1) * size
 
    allowed_sorts = {
        "id": "id",
        "method_type": "method_type",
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
                from mfa_methods
                where
                    (
                        :search is null
                        or method_type ilike '%' || :search || '%'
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
                    user_id,
                    method_type,
                    is_enabled,
                    created_at
                from mfa_methods
                where
                    (
                        :search is null
                        or method_type ilike '%' || :search || '%'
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
                "user_id": row.user_id,
                "method_type": row.method_type,
                "is_enabled": row.is_enabled,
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