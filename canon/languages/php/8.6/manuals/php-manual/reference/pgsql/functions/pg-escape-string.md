<!-- Source: PHP Documentation, php/doc-en, reference/pgsql/functions/pg-escape-string.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

pg_escape_string

Escape a string for query

# Description

    string pg_escape_string([PgSql\Connection $connection], string $string)

`pg_escape_string` escapes a string for querying the database. It returns an escaped string in the PostgreSQL format without quotes. `pg_escape_literal` is more preferred way to escape SQL parameters for PostgreSQL. `addslashes` must not be used with PostgreSQL. If the type of the column is bytea, `pg_escape_bytea` must be used instead. `pg_escape_identifier` must be used to escape identifiers (e.g. table names, field names)

# Parameters

`connection`  

`string`  
A `string` containing text to be escaped.

# Return Values

A `string` containing the escaped data.

# Changelog

| Version | Description |
|---------|-------------|

# Examples

<div class="example">

<div class="title">

`pg_escape_string` example

</div>

```
<?php 
  // Connect to the database
  $dbconn = pg_connect('dbname=foo');
  
  // Read in a text file (containing apostrophes and backslashes)
  $data = file_get_contents('letter.txt');
  
  // Escape the text data
  $escaped = pg_escape_string($data);
  
  // Insert it into the database
  pg_query("INSERT INTO correspondence (name, data) VALUES ('My letter', '{$escaped}')");
?>

    
```

</div>

# See Also

`pg_escape_bytea`
