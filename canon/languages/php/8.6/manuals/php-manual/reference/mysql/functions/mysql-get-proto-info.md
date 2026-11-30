<!-- Source: PHP Documentation, php/doc-en, reference/mysql/functions/mysql-get-proto-info.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

mysql_get_proto_info

Get MySQL protocol info

> [!WARNING]
> <div data-wrapper="1" role="alternatives">
>
> mysqli_get_proto_info
>
> </div>

# Description

    int mysql_get_proto_info([resource $link_identifier = NULL])

Retrieves the MySQL protocol.

# Parameters

# Return Values

Returns the MySQL protocol on success.

# Examples

<div class="example">

<div class="title">

`mysql_get_proto_info` example

</div>

```
<?php
$link = mysql_connect('localhost', 'mysql_user', 'mysql_password');
if (!$link) {
    die('Could not connect: ' . mysql_error());
}
printf("MySQL protocol version: %s\n", mysql_get_proto_info());
?>

   
```

    MySQL protocol version: 10

       

</div>

# See Also

mysql_get_client_info

mysql_get_host_info

mysql_get_server_info
