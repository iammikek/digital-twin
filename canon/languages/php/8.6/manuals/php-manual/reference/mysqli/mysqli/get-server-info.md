<!-- Source: PHP Documentation, php/doc-en, reference/mysqli/mysqli/get-server-info.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

mysqli::\$server_info

mysqli::get_server_info

mysqli_get_server_info

Returns the version of the MySQL server

# Description

string

mysqli-\>server_info

    string mysqli::get_server_info()

    string mysqli_get_server_info(mysqli $mysql)

Returns a string representing the version of the MySQL server that the MySQLi extension is connected to.

# Parameters

# Return Values

A character string representing the server version.

# Examples

<div class="example">

<div class="title">

`$mysqli->server_info` example

</div>

```
<?php

mysqli_report(MYSQLI_REPORT_ERROR | MYSQLI_REPORT_STRICT);
$mysqli = new mysqli("localhost", "my_user", "my_password");

/* print server version */
printf("Server version: %s\n", $mysqli->server_info);

   
```

```
<?php

mysqli_report(MYSQLI_REPORT_ERROR | MYSQLI_REPORT_STRICT);
$link = mysqli_connect("localhost", "my_user", "my_password");

/* print server version */
printf("Server version: %s\n", mysqli_get_server_info($link));

   
```

    Server version: 8.0.21

       

</div>

# See Also

`mysqli_get_client_info`, `mysqli_get_client_version`, `mysqli_get_server_version`
