<!-- Source: PHP Documentation, php/doc-en, reference/pgsql/functions/pg-socket.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

pg_socket

Get a read only handle to the socket underlying a PostgreSQL connection

# Description

    resource pg_socket(PgSql\Connection $connection)

`pg_socket` returns a read only `resource` corresponding to the socket underlying the given PostgreSQL connection.

# Parameters

`connection`  

# Return Values

A socket resource on success.

# Changelog

| Version | Description |
|---------|-------------|
