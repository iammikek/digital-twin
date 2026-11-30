<!-- Source: PHP Documentation, php/doc-en, reference/mysqli/mysqli_stmt/num-rows.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

mysqli_stmt::\$num_rows

mysqli_stmt::num_rows

mysqli_stmt_num_rows

Returns the number of rows fetched from the server

# Description

int

string

mysqli_stmt-\>num_rows

    int mysqli_stmt::num_rows()

    int mysqli_stmt_num_rows(mysqli_stmt $statement)

Returns the number of rows buffered in the statement. This function will only work after `mysqli_stmt_store_result` is called to buffer the entire result set in the statement handle.

This function returns `0` unless all rows have been fetched from the server.

# Parameters

# Return Values

An `int` representing the number of buffered rows. Returns `0` in unbuffered mode unless all rows have been fetched from the server.

# Examples

<div class="example">

<div class="title">

</div>

```
<?php

mysqli_report(MYSQLI_REPORT_ERROR | MYSQLI_REPORT_STRICT);
$mysqli = new mysqli("localhost", "my_user", "my_password", "world");

$query = "SELECT Name, CountryCode FROM City ORDER BY Name LIMIT 20";
$stmt = $mysqli->prepare($query);
$stmt->execute();

/* store the result in an internal buffer */
$stmt->store_result();

printf("Number of rows: %d.\n", $stmt->num_rows);

   
```

</div>

<div class="example">

<div class="title">

</div>

```
<?php

mysqli_report(MYSQLI_REPORT_ERROR | MYSQLI_REPORT_STRICT);
$link = mysqli_connect("localhost", "my_user", "my_password", "world");

$query = "SELECT Name, CountryCode FROM City ORDER BY Name LIMIT 20";
$stmt = mysqli_prepare($link, $query);
mysqli_stmt_execute($stmt);

/* store the result in an internal buffer */
mysqli_stmt_store_result($stmt);

printf("Number of rows: %d.\n", mysqli_stmt_num_rows($stmt));

   
```

    Number of rows: 20.

       

</div>

# See Also

`mysqli_stmt_store_result`, `mysqli_stmt_affected_rows`, `mysqli_prepare`
