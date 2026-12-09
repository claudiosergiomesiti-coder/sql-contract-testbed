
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

