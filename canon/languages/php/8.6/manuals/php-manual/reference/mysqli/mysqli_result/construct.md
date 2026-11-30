<!-- Source: PHP Documentation, php/doc-en, reference/mysqli/mysqli_result/construct.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

mysqli_result::\_\_construct

Constructs a

mysqli_result

object

# Description

<div data-wrapper="1" role="mysqli_result">

public

</div>

<div data-wrapper="1" role="mysqli_result">

mysqli_result::\_\_construct

</div>

<div data-wrapper="1" role="mysqli_result">

mysqli

</div>

<div data-wrapper="1" role="mysqli_result">

mysql

</div>

<div data-wrapper="1" role="mysqli_result">

int

</div>

<div data-wrapper="1" role="mysqli_result">

result_mode

</div>

<div data-wrapper="1" role="mysqli_result">

MYSQLI_STORE_RESULT

</div>

This method constructs a new `mysqli_result` object.

It can be used to create the `mysqli_result` object after calling the `mysqli_real_query` or `mysqli_multi_query` function. Constructing the object manually is equivalent to calling the `mysqli_store_result` or `mysqli_use_result` function.

# Parameters

`result_mode`  
The result mode can be one of 2 constants indicating how the result will be returned from the MySQL server.

`MYSQLI_STORE_RESULT` (default) - creates a `mysqli_result` object with buffered result set.

`MYSQLI_USE_RESULT` - creates a `mysqli_result` object with unbuffered result set. As long as there are pending records waiting to be fetched, the connection line will be busy and all subsequent calls will return error `Commands out of sync`. To avoid the error all records must be fetched from the server or the result set must be discarded by calling `mysqli_free_result`. The connection must remain open for the rows to be fetched.

# Errors/Exceptions

# Examples

<div class="example">

<div class="title">

Creation of a `mysqli_result` object

</div>

```
<?php

mysqli_report(MYSQLI_REPORT_ERROR | MYSQLI_REPORT_STRICT);
$mysqli = new mysqli("localhost", "my_user", "my_password", "world");

/* Select queries return a result set */
$mysqli->real_query("SELECT Name FROM City LIMIT 10");

$result = new mysqli_result($mysqli);
printf("Select returned %d rows.\n", $result->num_rows);

   
```

    Select returned 10 rows.

       

</div>

# See Also

`mysqli_multi_query`, `mysqli_real_query`, `mysqli_store_result`, `mysqli_use_result`
