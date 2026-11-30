<!-- Source: PHP Documentation, php/doc-en, reference/mysqli/mysqli/errno.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

mysqli::\$errno

mysqli_errno

Returns the error code for the most recent function call

# Description

int

mysqli-\>errno

    int mysqli_errno(mysqli $mysql)

Returns the last error code for the most recent MySQLi function call that can succeed or fail.

# Parameters

# Return Values

An error code value for the last call, if it failed. `0` means no error occurred.

# Examples

<div class="example">

<div class="title">

`$mysqli->errno` example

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
    printf("Errorcode: %d\n", $mysqli->errno);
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
    printf("Errorcode: %d\n", mysqli_errno($link));
}

/* close connection */
mysqli_close($link);
?>

   
```

    Errorcode: 1193

       

</div>

# See Also

`mysqli_connect_errno`, `mysqli_connect_error`, `mysqli_error`, `mysqli_sqlstate`
