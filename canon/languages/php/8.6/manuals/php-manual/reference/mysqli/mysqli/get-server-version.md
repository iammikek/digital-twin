<!-- Source: PHP Documentation, php/doc-en, reference/mysqli/mysqli/get-server-version.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

mysqli::\$server_version

mysqli_get_server_version

Returns the version of the MySQL server as an integer

# Description

int

mysqli-\>server_version

    int mysqli_get_server_version(mysqli $mysql)

The `mysqli_get_server_version` function returns the version of the server connected to (represented by the `mysql` parameter) as an integer.

# Parameters

# Return Values

An integer representing the server version.

The form of this version number is `main_version * 10000 + minor_version * 100 + sub_version` (i.e. version 4.1.0 is 40100).

# Examples

<div class="example">

<div class="title">

`$mysqli->server_version` example

</div>

```
<?php

mysqli_report(MYSQLI_REPORT_ERROR | MYSQLI_REPORT_STRICT);
$mysqli = new mysqli("localhost", "my_user", "my_password");

/* print server version */
printf("Server version: %d\n", $mysqli->server_version);

   
```

```
<?php

mysqli_report(MYSQLI_REPORT_ERROR | MYSQLI_REPORT_STRICT);
$link = mysqli_connect("localhost", "my_user", "my_password");

/* print server version */
printf("Server version: %d\n", mysqli_get_server_version($link));

   
```

    Server version: 80021

       

</div>

# See Also

`mysqli_get_client_info`, `mysqli_get_client_version`, `mysqli_get_server_info`
