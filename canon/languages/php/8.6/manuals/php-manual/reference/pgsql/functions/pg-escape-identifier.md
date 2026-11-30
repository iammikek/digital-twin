<!-- Source: PHP Documentation, php/doc-en, reference/pgsql/functions/pg-escape-identifier.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

pg_escape_identifier

Escape an identifier for insertion into a text field

# Description

    string pg_escape_identifier([PgSql\Connection $connection], string $string)

`pg_escape_identifier` escapes an identifier (e.g. table, field names) for querying the database. It returns an escaped identifier string for PostgreSQL server. `pg_escape_identifier` adds double quotes before and after data. Users should not add double quotes. Use of this function is recommended for identifier parameters in query. For SQL literals (i.e. parameters except bytea), `pg_escape_literal` or `pg_escape_string` must be used. For bytea type fields, `pg_escape_bytea` must be used instead.

# Parameters

`connection`  

`string`  
A `string` containing text to be escaped.

# Return Values

A `string` containing the escaped data, or `false` on failure.

# Changelog

| Version | Description |
|---------|-------------|

# Examples

<div class="example">

<div class="title">

`pg_escape_identifier` example

</div>

```
<?php 
  // Connect to the database
  $dbconn = pg_connect('dbname=foo');
  
  // Escape the table name data
  $escaped = pg_escape_identifier($table_name);
  
  // Select rows from $table_name
  pg_query("SELECT * FROM {$escaped};");
?>

    
```

</div>

# See Also

`pg_escape_literal`, `pg_escape_bytea`, `pg_escape_string`
