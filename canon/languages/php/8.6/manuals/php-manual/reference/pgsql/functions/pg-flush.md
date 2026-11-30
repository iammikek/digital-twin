<!-- Source: PHP Documentation, php/doc-en, reference/pgsql/functions/pg-flush.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

pg_flush

Flush outbound query data on the connection

# Description

    int pg_flush(PgSql\Connection $connection)

`pg_flush` flushes any outbound query data waiting to be sent on the connection.

# Parameters

`connection`  

# Return Values

Returns `true` if the flush was successful or no data was waiting to be flushed, `0` if part of the pending data was flushed but more remains.

# Changelog

| Version | Description |
|---------|-------------|
