<!-- Source: PHP Documentation, php/doc-en, reference/sqlite3/sqlite3/changes.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SQLite3::changes

Returns the number of database rows that were changed (or inserted or deleted) by the most recent SQL statement

# Description

    int SQLite3::changes()

Returns the number of database rows that were changed (or inserted or deleted) by the most recent SQL statement.

# Parameters

# Return Values

Returns an `int` value corresponding to the number of database rows changed (or inserted or deleted) by the most recent SQL statement.

# Examples

<div class="example">

<div class="title">

`SQLite3::changes` example

</div>

```
<?php
$db = new SQLite3('mysqlitedb.db');

$query = $db->exec('UPDATE counter SET views=0 WHERE page="test"');
if ($query) {
    echo 'Number of rows modified: ', $db->changes();
}
?>

    
```

</div>
