<!-- Source: PHP Documentation, php/doc-en, reference/sqlite3/sqlite3/close.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SQLite3::close

Closes the database connection

# Description

    bool SQLite3::close()

Closes the database connection.

# Parameters

# Return Values

# Examples

<div class="example">

<div class="title">

`SQLite3::close` example

</div>

```
<?php
$db = new SQLite3('mysqlitedb.db');
$db->close();
?>

    
```

</div>
