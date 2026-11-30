<!-- Source: PHP Documentation, php/doc-en, reference/pgsql/functions/pg-escape-bytea.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

pg_escape_bytea

Escape a string for insertion into a bytea field

# Description

    string pg_escape_bytea([PgSql\Connection $connection], string $string)

`pg_escape_bytea` escapes string for bytea datatype. It returns escaped string.

> [!NOTE]
> When you `SELECT` a bytea type, PostgreSQL returns octal byte values prefixed with '\\ (e.g. \032). Users are supposed to convert back to binary format manually.
>
> This function requires PostgreSQL 7.2 or later. With PostgreSQL 7.2.0 and 7.2.1, bytea values must be cast when you enable multi-byte support. i.e. `INSERT INTO test_table (image) VALUES ('$image_escaped'::bytea);` PostgreSQL 7.2.2 or later does not need a cast. The exception is when the client and backend character encoding does not match, and there may be multi-byte stream error. User must then cast to bytea to avoid this error.

# Parameters

`connection`  

`string`  
A `string` containing text or binary data to be inserted into a bytea column.

# Return Values

A `string` containing the escaped data.

# Changelog

| Version | Description |
|---------|-------------|

# Examples

<div class="example">

<div class="title">

`pg_escape_bytea` example

</div>

```
<?php 
  // Connect to the database
  $dbconn = pg_connect('dbname=foo');
  
  // Read in a binary file
  $data = file_get_contents('image1.jpg');
  
  // Escape the binary data
  $escaped = pg_escape_bytea($data);
  
  // Insert it into the database
  pg_query("INSERT INTO gallery (name, data) VALUES ('Pine trees', '{$escaped}')");
?>

    
```

</div>

# See Also

`pg_unescape_bytea`, `pg_escape_string`
