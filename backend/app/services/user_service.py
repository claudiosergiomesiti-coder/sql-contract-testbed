from sqlalchemy import text
 
from app.database import engine
 
 
def get_users():
 
    with engine.connect() as connection:
 
        result = connection.execute(
            text("""
                select
                    id,
                    username,
                    email,
                    role_id,
                    created_at
                from users
                order by id
            """)
        )
 
        return [
            {
                "id": row.id,
                "username": row.username,
                "email": row.email,
                "role_id": row.role_id,
                "created_at": row.created_at
            }
            for row in result
        ]
 
 
def get_user_by_id(user_id):
 
    with engine.connect() as connection:
 
        result = connection.execute(
            text("""
                select
                    id,
                    username,
                    email,
                    role_id,
                    created_at
                from users
                where id = :id
            """),
            {"id": user_id}
        )
 
        row = result.fetchone()
 
        if not row:
            return None
 
        return {
            "id": row.id,
            "username": row.username,
            "email": row.email,
            "role_id": row.role_id,
            "created_at": row.created_at
        }
 
 
def create_user(username, email, role_id):
 
    with engine.begin() as connection:
 
        result = connection.execute(
            text("""
                insert into users
                (
                    username,
                    email,
                    role_id
                )
                values
                (
                    :username,
                    :email,
                    :role_id
                )
                returning id
            """),
            {
                "username": username,
                "email": email,
                "role_id": role_id
            }
        )
 
        return result.scalar()
 
 
def update_user(user_id, username, email, role_id):
 
    with engine.begin() as connection:
 
        connection.execute(
            text("""
                update users
                set
                    username = :username,
                    email = :email,
                    role_id = :role_id
                where id = :id
            """),
            {
                "id": user_id,
                "username": username,
                "email": email,
                "role_id": role_id
            }
        )
 
 
def delete_user(user_id):
 
    with engine.begin() as connection:
 
        connection.execute(
            text("""
                delete from users
                where id = :id
            """),
            {
                "id": user_id
            }
        )