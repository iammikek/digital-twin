<!-- Source: PHP Documentation, php/doc-en, reference/pgsql/functions/pg-connect-poll.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

pg_connect_poll

Poll the status of an in-progress asynchronous PostgreSQL connection attempt

# Description

    int pg_connect_poll(PgSql\Connection $connection)

`pg_connect_poll` polls the status of a PostgreSQL connection created by calling `pg_connect` with the `PGSQL_CONNECT_ASYNC` option.

# Parameters

`connection`  

# Return Values

Returns `PGSQL_POLLING_FAILED`, `PGSQL_POLLING_READING`, `PGSQL_POLLING_WRITING`, `PGSQL_POLLING_OK`, or `PGSQL_POLLING_ACTIVE`.

# Changelog

| Version | Description |
|---------|-------------|
