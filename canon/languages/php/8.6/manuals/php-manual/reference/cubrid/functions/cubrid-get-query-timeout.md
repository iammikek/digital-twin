<!-- Source: PHP Documentation, php/doc-en, reference/cubrid/functions/cubrid-get-query-timeout.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

cubrid_get_query_timeout

Get the query timeout value of the request

# Description

    int cubrid_get_query_timeout(resource $req_identifier)

The `cubrid_get_query_timeout` function is used to get the query timeout of the request.

# Parameters

`req_identifier`  
Request identifier.

# Return Values

Returns the query timeout value in milliseconds of the current request on success,.

# Examples

<div class="example">

<div class="title">

`cubrid_get_query_timeout` example

</div>

```
<?php

$host = "localhost";
$port = 33000;
$db = "demodb";

$conn =
cubrid_connect_with_url("CUBRID:$host:$port:$db:::?login_timeout=50000&query_timeout=5000&disconnect_on_query_timeout=yes");

$req = cubrid_prepare($conn, "SELECT * FROM code");

$timeout = cubrid_get_query_timeout($req);
var_dump($timeout);

cubrid_set_query_timeout($req, 1000);
$timeout = cubrid_get_query_timeout($req);
var_dump($timeout);

cubrid_close($conn);
?>

   
```

    int(5000)
    int(1000)

       

</div>

# See Also

cubrid_set_query_timeout
