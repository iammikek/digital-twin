<!-- Source: PHP Documentation, php/doc-en, reference/mysqli/mysqli/get-proto-info.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

mysqli::\$protocol_version

mysqli_get_proto_info

Returns the version of the MySQL protocol used

# Description

int

mysqli-\>protocol_version

    int mysqli_get_proto_info(mysqli $mysql)

Returns an integer representing the MySQL protocol version used by the connection represented by the `mysql` parameter.

# Parameters

# Return Values

Returns an integer representing the protocol version.

# Examples

<div class="example">

<div class="title">

`$mysqli->protocol_version` example

</div>

```
<?php

mysqli_report(MYSQLI_REPORT_ERROR | MYSQLI_REPORT_STRICT);
$mysqli = new mysqli("localhost", "my_user", "my_password");

/* print protocol version */
printf("Protocol version: %d\n", $mysqli->protocol_version);

   
```

```
<?php

mysqli_report(MYSQLI_REPORT_ERROR | MYSQLI_REPORT_STRICT);
$link = mysqli_connect("localhost", "my_user", "my_password");

/* print protocol version */
printf("Protocol version: %d\n", mysqli_get_proto_info($link));

   
```

    Protocol version: 10

       

</div>

# See Also

`mysqli_get_host_info`
