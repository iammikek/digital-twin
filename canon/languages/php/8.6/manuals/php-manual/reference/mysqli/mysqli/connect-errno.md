<!-- Source: PHP Documentation, php/doc-en, reference/mysqli/mysqli/connect-errno.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

mysqli::\$connect_errno

mysqli_connect_errno

Returns the error code from last connect call

# Description

int

mysqli-\>connect_errno

    int mysqli_connect_errno()

Returns the error code from the last connection attempt.

# Parameters

# Return Values

An error code for the last connection attempt, if it failed. Zero means no error occurred.

Returns the last connection error code regardless of the instance on which it is called.

# Examples

<div class="example">

<div class="title">

`$mysqli->connect_errno` example

</div>

```
<?php

mysqli_report(MYSQLI_REPORT_OFF);
/* @ is used to suppress warnings */
$mysqli = @new mysqli('localhost', 'fake_user', 'wrong_password', 'does_not_exist');
if ($mysqli->connect_errno) {
    /* Use your preferred error logging method here */
    error_log('Connection error: ' . $mysqli->connect_errno);
}

   
```

```
<?php

mysqli_report(MYSQLI_REPORT_OFF);
/* @ is used to suppress warnings */
$link = @mysqli_connect('localhost', 'fake_user', 'wrong_password', 'does_not_exist');
if (!$link) {
    /* Use your preferred error logging method here */
    error_log('Connection error: ' . mysqli_connect_errno());
}

   
```

</div>

# See Also

`mysqli_connect`, `mysqli_connect_error`, `mysqli_errno`, `mysqli_error`, `mysqli_sqlstate`
