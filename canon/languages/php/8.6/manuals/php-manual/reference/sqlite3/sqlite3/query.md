<!-- Source: PHP Documentation, php/doc-en, reference/sqlite3/sqlite3/query.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SQLite3::query

Executes an SQL query

# Description

    SQLite3Result SQLite3::query(string $query)

Executes an SQL query, returning an `SQLite3Result` object. If the query does not yield a result (such as DML statements) the returned `SQLite3Result` object is not really usable. Use SQLite3::exec for such queries instead.

# Parameters

`query`  
The SQL query to execute.

# Return Values

Returns an `SQLite3Result` object, .

# Examples

<div class="example">

<div class="title">

`SQLite3::query` example

</div>

```
<?php
$db = new SQLite3('mysqlitedb.db');

$results = $db->query('SELECT bar FROM foo');
while ($row = $results->fetchArray()) {
    var_dump($row);
}
?>

    
```

</div>
