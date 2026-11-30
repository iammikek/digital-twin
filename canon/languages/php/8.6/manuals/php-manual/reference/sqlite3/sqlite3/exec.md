<!-- Source: PHP Documentation, php/doc-en, reference/sqlite3/sqlite3/exec.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SQLite3::exec

Executes a result-less query against a given database

# Description

    bool SQLite3::exec(string $query)

Executes a result-less query against a given database.

> [!NOTE]
> SQLite3 may need to create [temporary files](https://sqlite.org/tempfiles.html) during the execution of queries, so the respective directories may have to be writable.

# Parameters

`query`  
The SQL query to execute (typically an INSERT, UPDATE, or DELETE query).

# Return Values

Returns `true` if the query succeeded, `false` on failure.

# Examples

<div class="example">

<div class="title">

`SQLite3::exec` example

</div>

```
<?php
$db = new SQLite3('mysqlitedb.db');

$db->exec('CREATE TABLE bar (bar TEXT)');
?>

    
```

</div>
