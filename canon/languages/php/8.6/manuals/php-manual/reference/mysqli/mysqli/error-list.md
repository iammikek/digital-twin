<!-- Source: PHP Documentation, php/doc-en, reference/mysqli/mysqli/error-list.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

mysqli::\$error_list

mysqli_error_list

Returns a list of errors from the last command executed

# Description

array

mysqli-\>error_list

    array mysqli_error_list(mysqli $mysql)

Returns an array of errors for the most recent MySQLi function call that can succeed or fail.

# Parameters

# Return Values

A list of errors, each as an associative `array` containing the errno, error, and sqlstate.

# Examples

<div class="example">

<div class="title">

`$mysqli->error_list` example

</div>

```
<?php
$mysqli = new mysqli("localhost", "nobody", "");

/* check connection */
if (mysqli_connect_errno()) {
    printf("Connect failed: %s\n", mysqli_connect_error());
    exit();
}

if (!$mysqli->query("SET a=1")) {
    print_r($mysqli->error_list);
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
    print_r(mysqli_error_list($link));
}

/* close connection */
mysqli_close($link);
?>

   
```

    Array
    (
        [0] => Array
            (
                [errno] => 1193
                [sqlstate] => HY000
                [error] => Unknown system variable 'a'
            )

    )

       

</div>

# See Also

`mysqli_connect_errno`, `mysqli_connect_error`, `mysqli_error`, `mysqli_sqlstate`
