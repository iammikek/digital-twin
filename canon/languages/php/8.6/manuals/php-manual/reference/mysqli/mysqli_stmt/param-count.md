<!-- Source: PHP Documentation, php/doc-en, reference/mysqli/mysqli_stmt/param-count.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

mysqli_stmt::\$param_count

mysqli_stmt_param_count

Returns the number of parameters for the given statement

# Description

int

mysqli_stmt-\>param_count

    int mysqli_stmt_param_count(mysqli_stmt $statement)

Returns the number of parameter markers present in the prepared statement.

# Parameters

# Return Values

Returns an integer representing the number of parameters.

# Examples

<div class="example">

<div class="title">

</div>

```
<?php
$mysqli = new mysqli("localhost", "my_user", "my_password", "world");

/* check connection */
if (mysqli_connect_errno()) {
    printf("Connect failed: %s\n", mysqli_connect_error());
    exit();
}

if ($stmt = $mysqli->prepare("SELECT Name FROM Country WHERE Name=? OR Code=?")) {

    $marker = $stmt->param_count;
    printf("Statement has %d markers.\n", $marker);

    /* close statement */
    $stmt->close();
}

/* close connection */
$mysqli->close();
?>

   
```

</div>

<div class="example">

<div class="title">

</div>

```
<?php
$link = mysqli_connect("localhost", "my_user", "my_password", "world");

/* check connection */
if (mysqli_connect_errno()) {
    printf("Connect failed: %s\n", mysqli_connect_error());
    exit();
}

if ($stmt = mysqli_prepare($link, "SELECT Name FROM Country WHERE Name=? OR Code=?")) {

    $marker = mysqli_stmt_param_count($stmt);
    printf("Statement has %d markers.\n", $marker);

    /* close statement */
    mysqli_stmt_close($stmt);
}

/* close connection */
mysqli_close($link);
?>

   
```

    Statement has 2 markers.

       

</div>

# See Also

`mysqli_prepare`
