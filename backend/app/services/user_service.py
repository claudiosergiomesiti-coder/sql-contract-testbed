from sqlalchemy import text

from app.database import engine


allowed_sorts = {
    "id": "id",
    "username": "username",
    "email": "email",
    "role_id": "role_id",
    "created_at": "created_at",
}


def get_users(
    page=1,
    size=50,
    search=None,
    sort="id"
):

    offset = (page - 1) * size

    order_by = allowed_sorts.get(sort, "id")

    with engine.connect() as connection:

        count_result = connection.execute(
            text("select count(*) from users")
        )

        total = count_result.scalar()

        result = connection.execute(
            text(
                f"""
SELECT
    users.*,
    roles.name AS roles_name,
    roles.description AS roles_description,
    roles.created_at AS roles_created_at
FROM users
 

LEFT JOIN roles
    ON users.role_id
    =
    roles.id

order by {order_by} limit :size offset :offset"""
            ),
            {"size": size, "offset": offset}
        )

        items = []

        for row in result:

            item = dict(row._mapping)

            item["role"] = {
                "name": item.get("roles_name"),
                "description": item.get("roles_description"),
                "created_at": item.get("roles_created_at"),
            }

            item["user_permissions"] = []
            item["sessions"] = []
            item["login_events"] = []
            item["mfa_methods"] = []
            item["access_review_items"] = []
            item["sod_violations"] = []

            result_user_permissions = connection.execute(
                text("select * from user_permissions where user_id = :id"),
                {"id": item["id"]}
            )
            item["user_permissions"] = [
                dict(row._mapping)
                for row in result_user_permissions
            ]
            
            result_sessions = connection.execute(
                text("select * from sessions where user_id = :id"),
                {"id": item["id"]}
            )
            item["sessions"] = [
                dict(row._mapping)
                for row in result_sessions
            ]
            
            result_login_events = connection.execute(
                text("select * from login_events where user_id = :id"),
                {"id": item["id"]}
            )
            item["login_events"] = [
                dict(row._mapping)
                for row in result_login_events
            ]
            
            result_mfa_methods = connection.execute(
                text("select * from mfa_methods where user_id = :id"),
                {"id": item["id"]}
            )
            item["mfa_methods"] = [
                dict(row._mapping)
                for row in result_mfa_methods
            ]
            
            result_access_review_items = connection.execute(
                text("select * from access_review_items where user_id = :id"),
                {"id": item["id"]}
            )
            item["access_review_items"] = [
                dict(row._mapping)
                for row in result_access_review_items
            ]
            
            result_sod_violations = connection.execute(
                text("select * from sod_violations where user_id = :id"),
                {"id": item["id"]}
            )
            item["sod_violations"] = [
                dict(row._mapping)
                for row in result_sod_violations
            ]
            

            item.pop("roles_name", None)
            item.pop("roles_description", None)
            item.pop("roles_created_at", None)

            items.append(item)
        return {
            "page": page,
            "size": size,
            "total": total,
            "items": items
        }


def get_user_by_id(
    item_id
):

    with engine.connect() as connection:

        result = connection.execute(
            text(
                """

SELECT
    users.*,
    roles.name AS roles_name,
    roles.description AS roles_description,
    roles.created_at AS roles_created_at
FROM users
 

LEFT JOIN roles
    ON users.role_id
    =
    roles.id


where users.id = :id
"""
            ),
            {"id": item_id}
        )

        row = result.first()

        if row:
            item = dict(row._mapping)

            item["role"] = {
                "name": item.get("roles_name"),
                "description": item.get("roles_description"),
                "created_at": item.get("roles_created_at"),
            }

            item["user_permissions"] = []
            item["sessions"] = []
            item["login_events"] = []
            item["mfa_methods"] = []
            item["access_review_items"] = []
            item["sod_violations"] = []

            result_user_permissions = connection.execute(
                text("select * from user_permissions where user_id = :id"),
                {"id": item["id"]}
            )
            item["user_permissions"] = [
                dict(row._mapping)
                for row in result_user_permissions
            ]
            
            result_sessions = connection.execute(
                text("select * from sessions where user_id = :id"),
                {"id": item["id"]}
            )
            item["sessions"] = [
                dict(row._mapping)
                for row in result_sessions
            ]
            
            result_login_events = connection.execute(
                text("select * from login_events where user_id = :id"),
                {"id": item["id"]}
            )
            item["login_events"] = [
                dict(row._mapping)
                for row in result_login_events
            ]
            
            result_mfa_methods = connection.execute(
                text("select * from mfa_methods where user_id = :id"),
                {"id": item["id"]}
            )
            item["mfa_methods"] = [
                dict(row._mapping)
                for row in result_mfa_methods
            ]
            
            result_access_review_items = connection.execute(
                text("select * from access_review_items where user_id = :id"),
                {"id": item["id"]}
            )
            item["access_review_items"] = [
                dict(row._mapping)
                for row in result_access_review_items
            ]
            
            result_sod_violations = connection.execute(
                text("select * from sod_violations where user_id = :id"),
                {"id": item["id"]}
            )
            item["sod_violations"] = [
                dict(row._mapping)
                for row in result_sod_violations
            ]
            

            item.pop("roles_name", None)
            item.pop("roles_description", None)
            item.pop("roles_created_at", None)

            return item
        return None

def delete_user(
    item_id
):

    with engine.connect() as connection:

        connection.execute(
            text(
                """
delete from users
where id = :id
"""
            ),
            {"id": item_id}
        )

        connection.commit()

        return {"deleted": True, "id": item_id}



def update_user(
    item_id,
    data
):

    data["id"] = item_id

    with engine.connect() as connection:

        connection.execute(
            text(
                """
update users
set
        username = :username,
        email = :email,
        role_id = :role_id,
        created_at = :created_at
where id = :id
"""
            ),
            data
        )

        connection.commit()

        return {"updated": True, "id": item_id}