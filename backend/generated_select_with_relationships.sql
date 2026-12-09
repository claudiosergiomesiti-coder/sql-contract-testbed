
SELECT
    mfa_methods.*
FROM mfa_methods
 

LEFT JOIN users
    ON mfa_methods.user_id
    =
    users.id

