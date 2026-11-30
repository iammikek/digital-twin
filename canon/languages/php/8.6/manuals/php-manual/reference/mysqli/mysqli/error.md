<!-- Source: PHP Documentation, php/doc-en, reference/mysqli/mysqli/error.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

mysqli::\$error

mysqli_error

Returns a string description of the last error

# Description

string

mysqli-\>error

    string mysqli_error(mysqli $mysql)

Returns the last error message for the most recent MySQLi function call that can succeed or fail.

# Parameters

# Return Values

A string that describes the error. An empty string if no error occurred.

# Examples

<div class="example">

<div class="title">

`$mysqli->error` example

</div>

```
<?php
$mysqli = new mysqli("localhost", "my_user", "my_password", "world");

/* check connection */
if ($mysqli->connect_errno) {
    printf("Connect failed: %s\n", $mysqli->connect_error);
    exit();
}

if (!$mysqli->query("SET a=1")) {
    printf("Error message: %s\n", $mysqli->error);
}

/* close connection */
$mysqli->close();
?>

   
```

```
<?php
$link = mysqli_connect("localhost", "my_user", "my_password", "world");

/* check connection */
if (mysqli_connect_errno()) {
    printf("Connect failed: %s\n", mysqli_connect_error());
    exit();
}

if (!mysqli_query($link, "SET a=1")) {
    printf("Error message: %s\n", mysqli_error($link));
}

/* close connection */
mysqli_close($link);
?>

   
```

    Error message: Unknown system variable 'a'

       

</div>

# See Also

`mysqli_connect_errno`, `mysqli_connect_error`, `mysqli_errno`, `mysqli_sqlstate`
