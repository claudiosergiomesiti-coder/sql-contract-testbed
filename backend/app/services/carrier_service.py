from sqlalchemy import text

from app.database import engine


allowed_sorts = {
    "id": "id",
    "name": "name",
    "contact_email": "contact_email",
}


def get_carriers(
    page=1,
    size=50,
    search=None,
    sort="id"
):

    offset = (page - 1) * size

    order_by = allowed_sorts.get(sort, "id")

    with engine.connect() as connection:

        count_result = connection.execute(
            text("select count(*) from carriers")
        )

        total = count_result.scalar()

        result = connection.execute(
            text(
                f"""select * from carriers order by {order_by} limit :size offset :offset"""
            ),
            {"size": size, "offset": offset}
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


def get_carrier_by_id(
    item_id
):

    with engine.connect() as connection:

        result = connection.execute(
            text(
                """
select *
from carriers
where id = :id
"""
            ),
            {"id": item_id}
        )

        row = result.first()

        if row:
            return dict(row._mapping)

        return None


def delete_carrier(
    item_id
):

    with engine.connect() as connection:

        connection.execute(
            text(
                """
delete from carriers
where id = :id
"""
            ),
            {"id": item_id}
        )

        connection.commit()

        return {"deleted": True, "id": item_id}



def update_carrier(
    item_id,
    data
):

    data["id"] = item_id

    with engine.connect() as connection:

        connection.execute(
            text(
                """
update carriers
set
        name = :name,
        contact_email = :contact_email
where id = :id
"""
            ),
            data
        )

        connection.commit()

        return {"updated": True, "id": item_id}