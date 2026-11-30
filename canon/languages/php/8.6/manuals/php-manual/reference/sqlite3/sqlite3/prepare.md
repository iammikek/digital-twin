<!-- Source: PHP Documentation, php/doc-en, reference/sqlite3/sqlite3/prepare.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SQLite3::prepare

Prepares an SQL statement for execution

# Description

    SQLite3Stmt SQLite3::prepare(string $query)

Prepares an SQL statement for execution and returns an `SQLite3Stmt` object.

# Parameters

`query`  
The SQL query to prepare.

# Return Values

Returns an `SQLite3Stmt` object on success.

# Examples

<div class="example">

<div class="title">

`SQLite3::prepare` example

</div>

```
<?php
$db = new SQLite3('mysqlitedb.db');

$db->exec('CREATE TABLE foo (id INTEGER, bar STRING)');
$db->exec("INSERT INTO foo (id, bar) VALUES (1, 'This is a test')");

$stmt = $db->prepare('SELECT bar FROM foo WHERE id=:id');
$stmt->bindValue(':id', 1, SQLITE3_INTEGER);

$result = $stmt->execute();
var_dump($result->fetchArray());
?>

    
```

</div>

# See Also

SQLite3Stmt::paramCount

SQLite3Stmt::bindValue

SQLite3Stmt::bindParam
