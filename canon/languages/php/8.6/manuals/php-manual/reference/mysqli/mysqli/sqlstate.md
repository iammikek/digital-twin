<!-- Source: PHP Documentation, php/doc-en, reference/mysqli/mysqli/sqlstate.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

mysqli::\$sqlstate

mysqli_sqlstate

Returns the SQLSTATE error from previous MySQL operation

# Description

string

mysqli-\>sqlstate

    string mysqli_sqlstate(mysqli $mysql)

Returns a string containing the SQLSTATE error code for the last error. The error code consists of five characters. `'00000'` means no error. The values are specified by ANSI SQL and ODBC. For a list of possible values, see <https://dev.mysql.com/doc/mysql/en/error-handling.html>.

> [!NOTE]
> Note that not all MySQL errors are yet mapped to SQLSTATEs. The value `HY000` (general error) is used for unmapped errors.

# Parameters

# Return Values

Returns a string containing the SQLSTATE error code for the last error. The error code consists of five characters. `'00000'` means no error.

# Examples

<div class="example">

<div class="title">

`$mysqli->sqlstate` example

</div>

```
<?php

mysqli_report(MYSQLI_REPORT_ERROR | MYSQLI_REPORT_STRICT);
$mysqli = new mysqli("localhost", "my_user", "my_password", "world");

/* Table City already exists, so we should get an error */
try {
    $mysqli->query("CREATE TABLE City (ID INT, Name VARCHAR(30))");
} catch (mysqli_sql_exception) {
    printf("Error - SQLSTATE %s.\n", $mysqli->sqlstate);
}

   
```

```
<?php

mysqli_report(MYSQLI_REPORT_ERROR | MYSQLI_REPORT_STRICT);
$link = mysqli_connect("localhost", "my_user", "my_password", "world");

/* Table City already exists, so we should get an error */
try {
    mysqli_query($link, "CREATE TABLE City (ID INT, Name VARCHAR(30))");
} catch (mysqli_sql_exception) {
    printf("Error - SQLSTATE %s.\n", mysqli_sqlstate($link));
}

   
```

    Error - SQLSTATE 42S01.

       

</div>

# See Also

`mysqli_errno`, `mysqli_error`
