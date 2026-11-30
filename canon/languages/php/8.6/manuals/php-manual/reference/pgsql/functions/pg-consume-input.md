<!-- Source: PHP Documentation, php/doc-en, reference/pgsql/functions/pg-consume-input.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

pg_consume_input

Reads input on the connection

# Description

    bool pg_consume_input(PgSql\Connection $connection)

`pg_consume_input` consumes any input waiting to be read from the database server.

# Parameters

`connection`  

# Return Values

`true` if no error occurred, or `false` if there was an error. Note that `true` does not necessarily indicate that input was waiting to be read.

# Changelog

| Version | Description |
|---------|-------------|
