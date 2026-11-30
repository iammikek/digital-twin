<!-- Source: PHP Documentation, php/doc-en, reference/mysqli/mysqli/connect-error.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

mysqli::\$connect_error

mysqli_connect_error

Returns a description of the last connection error

# Description

string

null

mysqli-\>connect_error

    string mysqli_connect_error()

Returns the error message from the last connection attempt.

# Parameters

# Return Values

A string that describes the error. `null` is returned if no error occurred.

Returns the last connection error regardless of the instance on which it is called.

# Examples

<div class="example">

<div class="title">

`$mysqli->connect_error` example

</div>

```
<?php

mysqli_report(MYSQLI_REPORT_OFF);
/* @ is used to suppress warnings */
$mysqli = @new mysqli('localhost', 'fake_user', 'wrong_password', 'does_not_exist');
if ($mysqli->connect_error) {
    /* Use your preferred error logging method here */
    error_log('Connection error: ' . $mysqli->connect_error);
}

   
```

```
<?php

mysqli_report(MYSQLI_REPORT_OFF);
/* @ is used to suppress warnings */
$link = @mysqli_connect('localhost', 'fake_user', 'wrong_password', 'does_not_exist');
if (!$link) {
    /* Use your preferred error logging method here */
    error_log('Connection error: ' . mysqli_connect_error());
}

   
```

</div>

# See Also

`mysqli_connect`, `mysqli_connect_errno`, `mysqli_errno`, `mysqli_error`, `mysqli_sqlstate`
