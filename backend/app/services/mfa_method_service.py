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
        "user_id": "user_id",
        "method_type": "method_type",
        "is_enabled": "is_enabled",
        "created_at": "created_at",

    }

    order_by = allowed_sorts.get(
        sort,
        "id"
    )

    with engine.connect() as connection:

        count_result = connection.execute(
            text(
                "select count(*) from mfa_methods"
            )
        )

        total = count_result.scalar()

        result = connection.execute(
            text(
                f'''
                select *
                from mfa_methods
                order by {order_by}
                limit :size
                offset :offset
                '''
            ),
            {
                "size": size,
                "offset": offset
            }
        )

        items = [
            dict(row._mapping)
            for row in result
        ]

        return {
            "page": page,
            "size": size,
            "total": total,
            "items": items
        }