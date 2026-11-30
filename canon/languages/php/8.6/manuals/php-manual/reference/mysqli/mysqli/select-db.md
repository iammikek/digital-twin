<!-- Source: PHP Documentation, php/doc-en, reference/mysqli/mysqli/select-db.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

mysqli::select_db

mysqli_select_db

Selects the default database for database queries

# Description

    bool mysqli::select_db(string $database)

    bool mysqli_select_db(mysqli $mysql, string $database)

Selects the default database to be used when performing queries against the database connection.

> [!NOTE]
> This function should only be used to change the default database for the connection. You can select the default database with the 4th parameter in `mysqli_connect`.

# Parameters

`database`  
The database name.

# Return Values

# Errors/Exceptions

# Examples

<div class="example">

<div class="title">

mysqli::select_db example

</div>

```
<?php

mysqli_report(MYSQLI_REPORT_ERROR | MYSQLI_REPORT_STRICT);
$mysqli = new mysqli("localhost", "my_user", "my_password", "test");

/* get the name of the current default database */
$result = $mysqli->query("SELECT DATABASE()");
$row = $result->fetch_row();
printf("Default database is %s.\n", $row[0]);

/* change default database to "world" */
$mysqli->select_db("world");

/* get the name of the current default database */
$result = $mysqli->query("SELECT DATABASE()");
$row = $result->fetch_row();
printf("Default database is %s.\n", $row[0]);

   
```

```
<?php

mysqli_report(MYSQLI_REPORT_ERROR | MYSQLI_REPORT_STRICT);
$link = mysqli_connect("localhost", "my_user", "my_password", "test");

/* get the name of the current default database */
$result = mysqli_query($link, "SELECT DATABASE()");
$row = mysqli_fetch_row($result);
printf("Default database is %s.\n", $row[0]);

/* change default database to "world" */
mysqli_select_db($link, "world");

/* get the name of the current default database */
$result = mysqli_query($link, "SELECT DATABASE()");
$row = mysqli_fetch_row($result);
printf("Default database is %s.\n", $row[0]);

   
```

    Default database is test.
    Default database is world.

       

</div>

# See Also

`mysqli_connect`, `mysqli_real_connect`
