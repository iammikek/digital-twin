<!-- Source: PHP Documentation, php/doc-en, reference/mysqli/mysqli/get-host-info.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

mysqli::\$host_info

mysqli_get_host_info

Returns a string representing the type of connection used

# Description

string

mysqli-\>host_info

    string mysqli_get_host_info(mysqli $mysql)

Returns a string describing the connection represented by the `mysql` parameter (including the server host name).

# Parameters

# Return Values

A character string representing the server hostname and the connection type.

# Examples

<div class="example">

<div class="title">

`$mysqli->host_info` example

</div>

```
<?php

mysqli_report(MYSQLI_REPORT_ERROR | MYSQLI_REPORT_STRICT);
$mysqli = new mysqli("localhost", "my_user", "my_password", "world");

/* print host information */
printf("Host info: %s\n", $mysqli->host_info);

   
```

```
<?php

mysqli_report(MYSQLI_REPORT_ERROR | MYSQLI_REPORT_STRICT);
$link = mysqli_connect("localhost", "my_user", "my_password", "world");

/* print host information */
printf("Host info: %s\n", mysqli_get_host_info($link));

   
```

    Host info: Localhost via UNIX socket

       

</div>

# See Also

`mysqli_get_proto_info`
