<!-- Source: PHP Documentation, php/doc-en, reference/pgsql/functions/pg-change-password.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

pg_change_password

Change a PostgreSQL user's password

# Description

    bool pg_change_password(PgSql\Connection $connection, string $user, string $password)

`pg_change_password` changes the password of a PostgreSQL user. This function uses the `PQchangePassword` libpq function which handles password encryption automatically based on the server's settings.

# Parameters

`connection`  

`user`  
The name of the PostgreSQL user whose password to change.

`password`  
The new password.

# Return Values

# See Also

pg_connect
