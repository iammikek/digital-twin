<!-- Source: PHP Documentation, php/doc-en, reference/sqlite3/sqlite3/backup.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SQLite3::backup

Backup one database to another database

# Description

    bool SQLite3::backup(SQLite3 $destination, [string $sourceDatabase = "main"], [string $destinationDatabase = "main"])

SQLite3::backup copies the contents of one database into another, overwriting the contents of the destination database. It is useful either for creating backups of databases or for copying in-memory databases to or from persistent files.

> [!TIP]
> As of SQLite 3.27.0 (2019-02-07), it is also possible to use the statement `VACUUM INTO 'file.db';` to backup the database to a new file.

# Parameters

`destination`  
A database connection opened with SQLite3::open.

`sourceDatabase`  
The database name is `"main"` for the main database, `"temp"` for the temporary database, or the name specified after the `AS` keyword in an `ATTACH` statement for an attached database.

`destinationDatabase`  
Analogous to `sourceDatabase` but for the `destination`.

# Return Values

# Examples

<div id="sqlite3.backup.example.basic" class="example">

<div class="title">

Backup an existing database

</div>

```
<?php
// $conn is a connection to an already opened sqlite3 database

$backup = new SQLite3('backup.sqlite');
$conn->backup($backup);
?>

   
```

</div>
