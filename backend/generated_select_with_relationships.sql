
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

