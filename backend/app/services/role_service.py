from sqlalchemy import text

from app.database import engine


allowed_sorts = {
    "id": "id",
    "name": "name",
    "description": "description",
    "created_at": "created_at",
}


def get_roles(
    page=1,
    size=50,
    search=None,
    sort="id"
):

    offset = (page - 1) * size

    order_by = allowed_sorts.get(sort, "id")

    with engine.connect() as connection:

        count_result = connection.execute(
            text("select count(*) from roles")
        )

        total = count_result.scalar()

        result = connection.execute(
            text(
                f"""
SELECT
    roles.*
FROM roles
 

order by {order_by} limit :size offset :offset"""
            ),
            {"size": size, "offset": offset}
        )

        items = []

        for row in result:

            item = dict(row._mapping)

            

            item["users"] = []
            item["role_permissions"] = []

            result_users = connection.execute(
                text("select * from users where role_id = :id"),
                {"id": item["id"]}
            )
            item["users"] = [
                dict(row._mapping)
                for row in result_users
            ]
            
            result_role_permissions = connection.execute(
                text("select * from role_permissions where role_id = :id"),
                {"id": item["id"]}
            )
            item["role_permissions"] = [
                dict(row._mapping)
                for row in result_role_permissions
            ]
            


            items.append(item)
        return {
            "page": page,
            "size": size,
            "total": total,
            "items": items
        }


def get_role_by_id(
    item_id
):

    with engine.connect() as connection:

        result = connection.execute(
            text(
                """

SELECT
    roles.*
FROM roles
 


where roles.id = :id
"""
            ),
            {"id": item_id}
        )

        row = result.first()

        if row:
            item = dict(row._mapping)

            

            item["users"] = []
            item["role_permissions"] = []

            result_users = connection.execute(
                text("select * from users where role_id = :id"),
                {"id": item["id"]}
            )
            item["users"] = [
                dict(row._mapping)
                for row in result_users
            ]
            
            result_role_permissions = connection.execute(
                text("select * from role_permissions where role_id = :id"),
                {"id": item["id"]}
            )
            item["role_permissions"] = [
                dict(row._mapping)
                for row in result_role_permissions
            ]
            


            return item
        return None

def delete_role(
    item_id
):

    with engine.connect() as connection:

        connection.execute(
            text(
                """
delete from roles
where id = :id
"""
            ),
            {"id": item_id}
        )

        connection.commit()

        return {"deleted": True, "id": item_id}



def update_role(
    item_id,
    data
):

    data["id"] = item_id

    with engine.connect() as connection:

        connection.execute(
            text(
                """
update roles
set
        name = :name,
        description = :description,
        created_at = :created_at
where id = :id
"""
            ),
            data
        )

        connection.commit()

        return {"updated": True, "id": item_id}