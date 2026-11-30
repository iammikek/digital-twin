<!-- Source: PHP Documentation, php/doc-en, reference/mysqli/mysqli/get-client-info.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

mysqli::\$client_info

mysqli::get_client_info

mysqli_get_client_info

Get MySQL client info

# Description

string

mysqli-\>client_info

    string mysqli::get_client_info()

    string mysqli_get_client_info([mysqli $mysql = null])

Returns a string that represents the MySQL client library version.

# Parameters

# Return Values

A string that represents the MySQL client library version.

# Changelog

| Version | Description |
|----|----|
| 8.1.0 | Calling `mysqli_get_client_info` with the `mysql` argument has been deprecated. This function never required a parameter, but incorrectly allowed it as an optional parameter. |
| 8.1.0 | The object-oriented style mysqli::get_client_info has been deprecated. |

# Examples

<div class="example">

<div class="title">

mysqli_get_client_info

</div>

```
<?php

/* We don't need a connection to determine
   the version of mysql client library */

printf("Client library version: %s\n", mysqli_get_client_info());
?>

    
```

</div>

# See Also

`mysqli_get_client_version`, `mysqli_get_server_info`, `mysqli_get_server_version`
