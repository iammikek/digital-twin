<!-- Source: PHP Documentation, php/doc-en, reference/pgsql/functions/pg-set-client-encoding.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

pg_set_client_encoding

Set the client encoding

# Description

    int pg_set_client_encoding([PgSql\Connection $connection], string $encoding)

`pg_set_client_encoding` sets the client encoding and returns 0 if success or -1 if error.

PostgreSQL will automatically convert data in the backend database encoding into the frontend encoding.

> [!NOTE]
> The function used to be called `pg_setclientencoding`.

# Parameters

`connection`  

`encoding`  
The required client encoding. One of `SQL_ASCII`, `EUC_JP`, `EUC_CN`, `EUC_KR`, `EUC_TW`, `UNICODE`, `MULE_INTERNAL`, `LATINX` (X=1...9), `KOI8`, `WIN`, `ALT`, `SJIS`, `BIG5` or `WIN1250`.

The exact list of available encodings depends on your PostgreSQL version, so check your PostgreSQL manual for a more specific list.

# Return Values

Returns `0` on success or `-1` on error.

# Changelog

| Version | Description |
|---------|-------------|

# Examples

<div class="example">

<div class="title">

`pg_set_client_encoding` example

</div>

```
<?php

$conn = pg_pconnect("dbname=publisher");
if (!$conn) {
  echo "An error occurred.\n";
  exit;
}

// Set the client encoding to UNICODE.  Data will be automatically
// converted from the backend encoding to the frontend.
pg_set_client_encoding($conn, "UNICODE");

$result = pg_query($conn, "SELECT author, email FROM authors");
if (!$result) {
  echo "An error occurred.\n";
  exit;
}

// Write out UTF-8 data
while ($row = pg_fetch_row($result)) {
  echo "Author: $row[0]  E-mail: $row[1]";
  echo "<br />\n";
}
 
?>

    
```

</div>

# See Also

`pg_client_encoding`
