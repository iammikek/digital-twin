<!-- Source: PHP Documentation, php/doc-en, reference/pgsql/functions/pg-client-encoding.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

pg_client_encoding

Gets the client encoding

# Description

    string pg_client_encoding([PgSql\Connection $connection = null])

PostgreSQL supports automatic character set conversion between server and client for certain character sets. `pg_client_encoding` returns the client encoding as a string. The returned string will be one of the standard PostgreSQL encoding identifiers.

> [!NOTE]
> If libpq is compiled without multibyte encoding support, `pg_client_encoding` always returns `SQL_ASCII`. Supported encoding depends on PostgreSQL version. Refer to the PostgreSQL Documentation supported encodings.
>
> The function used to be called `pg_clientencoding`.

# Parameters

`connection`  

# Return Values

The client encoding.

# Changelog

| Version | Description                   |
|---------|-------------------------------|
| 8.0.0   | `connection` is now nullable. |

# Examples

<div class="example">

<div class="title">

`pg_client_encoding` example

</div>

```
<?php
// Assume $conn is a connection to a ISO-8859-1 database
$encoding = pg_client_encoding($conn);

echo "Client encoding is: ", $encoding, "\n";
?>

    
```

    Client encoding is: ISO-8859-1

        

</div>

# See Also

`pg_set_client_encoding`
