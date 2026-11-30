<!-- Source: PHP Documentation, php/doc-en, reference/pgsql/functions/pg-dbname.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

pg_dbname

Get the database name

# Description

    string pg_dbname([PgSql\Connection $connection = null])

`pg_dbname` returns the name of the database that the given PostgreSQL `connection` instance.

# Parameters

`connection`  

# Return Values

A `string` containing the name of the database the `connection` is to.

# Changelog

| Version | Description                   |
|---------|-------------------------------|
| 8.0.0   | `connection` is now nullable. |

# Examples

<div class="example">

<div class="title">

`pg_dbname` example

</div>

```
<?php
  error_reporting(E_ALL);

  pg_connect("host=localhost port=5432 dbname=mary");
  echo pg_dbname(); // mary
?>

    
```

</div>
