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
                f"""
SELECT
    mfa_methods.*,
    users.username AS users_username,
    users.email AS users_email,
    users.role_id AS users_role_id,
    users.created_at AS users_created_at
FROM mfa_methods
 

LEFT JOIN users
    ON mfa_methods.user_id
    =
    users.id

order by {order_by} limit :size offset :offset"""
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

            item.pop("users_username", None)
            item.pop("users_email", None)
            item.pop("users_role_id", None)
            item.pop("users_created_at", None)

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

SELECT
    mfa_methods.*,
    users.username AS users_username,
    users.email AS users_email,
    users.role_id AS users_role_id,
    users.created_at AS users_created_at
FROM mfa_methods
 

LEFT JOIN users
    ON mfa_methods.user_id
    =
    users.id


where mfa_methods.id = :id
"""
            ),
            {"id": item_id}
        )

        row = result.first()

        if row:
            item = dict(row._mapping)

            item["user"] = {
                "username": item.get("users_username"),
                "email": item.get("users_email"),
                "role_id": item.get("users_role_id"),
                "created_at": item.get("users_created_at"),
            }

            item.pop("users_username", None)
            item.pop("users_email", None)
            item.pop("users_role_id", None)
            item.pop("users_created_at", None)

            return item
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