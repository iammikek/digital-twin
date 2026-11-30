<!-- Source: PHP Documentation, php/doc-en, reference/sqlite3/sqlite3stmt/getsql.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SQLite3Stmt::getSQL

Get the SQL of the statement

# Description

    string SQLite3Stmt::getSQL([bool $expand = false])

Retrieves the SQL of the prepared statement. If `expand` is `false`, the unmodified SQL is retrieved. If `expand` is `true`, all query parameters are replaced with their bound values, or with an SQL `NULL`, if not already bound.

# Parameters

`expand`  
Whether to retrieve the expanded SQL. Passing `true` is only supported as of libsqlite 3.14.

# Return Values

Returns the SQL of the prepared statement, .

# Errors/Exceptions

If `expand` is `true`, but the libsqlite version is less than 3.14, an error of level `E_WARNING` or an `Exception` is issued, according to SQLite3::enableExceptions.

# Examples

<div id="sqlite3stmt.getsql.example.expanded" class="example">

<div class="title">

Inspecting the expanded SQL

</div>

```
<?php
$db = new SQLite3(':memory:');
$stmt = $db->prepare("SELECT :a, ?, :c");
$stmt->bindValue(':a', 'foo');
$answer = 42;
$stmt->bindParam(2, $answer);
var_dump($stmt->getSQL(true));
?>

   
```

    string(24) "SELECT 'foo', '42', NULL"

       

</div>
