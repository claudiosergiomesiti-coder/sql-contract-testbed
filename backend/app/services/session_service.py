from sqlalchemy import text
 
from app.database import engine

def get_sessions(
    page=1,
    size=50,
    search=None,
    sort="id"
):

    offset = (page - 1) * size

    allowed_sorts = {
        "id": "id",
        "created_at": "created_at",
        "expires_at": "expires_at"
    }

    order_by = allowed_sorts.get(
        sort,
        "id"
    )

    with engine.connect() as connection:

        count_result = connection.execute(
            text("""
                select count(*)
                from sessions
                where
                    (
                        :search is null
                        or session_token ilike '%' || :search || '%'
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
                    session_token,
                    created_at,
                    expires_at
                from sessions
                where
                    (
                        :search is null
                        or session_token ilike '%' || :search || '%'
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
                "session_token": row.session_token,
                "created_at": row.created_at,
                "expires_at": row.expires_at
            }
            for row in result
        ]

        return {
            "page": page,
            "size": size,
            "total": total,
            "items": items
        } 
 
     
    sessions = []
 
    for row in result:
        sessions.append(
            {
                "id": row.id,
                "user_id": row.user_id,
                "session_token": row.session_token,
                "created_at": str(row.created_at),
                "expires_at": str(row.expires_at)
            }
        )
 
    connection.close()
 
    return sessions