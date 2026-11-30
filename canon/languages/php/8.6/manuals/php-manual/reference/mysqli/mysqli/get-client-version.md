<!-- Source: PHP Documentation, php/doc-en, reference/mysqli/mysqli/get-client-version.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

mysqli::\$client_version

mysqli_get_client_version

Returns the MySQL client version as an integer

# Description

int

mysqli-\>client_version

    int mysqli_get_client_version()

Returns client version number as an integer.

# Parameters

# Return Values

A number that represents the MySQL client library version in format: `main_version*10000 + minor_version *100 + sub_version`. For example, 4.1.0 is returned as 40100.

This is useful to quickly determine the version of the client library to know if some capability exists.

# Examples

<div class="example">

<div class="title">

mysqli_get_client_version

</div>

```
<?php

/* We don't need a connection to determine
   the version of mysql client library */

printf("Client library version: %d\n", mysqli_get_client_version());
?>

    
```

</div>

# See Also

`mysqli_get_client_info`, `mysqli_get_server_info`, `mysqli_get_server_version`
