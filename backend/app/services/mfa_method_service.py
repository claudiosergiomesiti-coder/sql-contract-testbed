from sqlalchemy import text

from app.database import engine


allowed_sorts = {
    "id": "id",
    "user_id": "user_id",
    "method_type": "method_type",
    "is_enabled": "is_enabled",
    "created_at": "created_at",
}


def get_mfa_methods(
    page=1,
    size=50,
    search=None,
    sort="id"
):

    offset = (page - 1) * size

    order_by = allowed_sorts.get(sort, "id")

    with engine.connect() as connection:

        count_result = connection.execute(
            text("select count(*) from mfa_methods")
        )

        total = count_result.scalar()

        result = connection.execute(
            text(
                f"""select * from mfa_methods order by {order_by} limit :size offset :offset"""
            ),
            {"size": size, "offset": offset}
        )

        items = []

        for row in result:

            item = dict(row._mapping)

            item["user"] = {
                "username": item.get("users_username"),
                "email": item.get("users_email"),
                "role_id": item.get("users_role_id"),
                "created_at": item.get("users_created_at"),
            }

            items.append(item)
        return {
            "page": page,
            "size": size,
            "total": total,
            "items": items
        }


def get_mfa_method_by_id(
    item_id
):

    with engine.connect() as connection:

        result = connection.execute(
            text(
                """
select *
from mfa_methods
where id = :id
"""
            ),
            {"id": item_id}
        )

        row = result.first()

        if row:
            return dict(row._mapping)

        return None


def delete_mfa_method(
    item_id
):

    with engine.connect() as connection:

        connection.execute(
            text(
                """
delete from mfa_methods
where id = :id
"""
            ),
            {"id": item_id}
        )

        connection.commit()

        return {"deleted": True, "id": item_id}



def update_mfa_method(
    item_id,
    data
):

    data["id"] = item_id

    with engine.connect() as connection:

        connection.execute(
            text(
                """
update mfa_methods
set
        user_id = :user_id,
        method_type = :method_type,
        is_enabled = :is_enabled,
        created_at = :created_at
where id = :id
"""
            ),
            data
        )

        connection.commit()

        return {"updated": True, "id": item_id}