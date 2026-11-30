<!-- Source: PHP Documentation, php/doc-en, reference/mysql/functions/mysql-get-host-info.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

mysql_get_host_info

Get MySQL host info

> [!WARNING]
> <div data-wrapper="1" role="alternatives">
>
> mysqli_get_host_info
>
> </div>
>
> <div data-wrapper="1" role="alternatives">
>
> PDO::getAttribute
>
> </div>
>
> <div data-wrapper="1" role="alternatives">
>
> with
>
> </div>
>
> <div data-wrapper="1" role="alternatives">
>
> attribute
>
> </div>
>
> <div data-wrapper="1" role="alternatives">
>
> as
>
> </div>
>
> <div data-wrapper="1" role="alternatives">
>
> PDO::ATTR_CONNECTION_STATUS
>
> </div>

# Description

    string mysql_get_host_info([resource $link_identifier = NULL])

Describes the type of connection in use for the connection, including the server host name.

# Parameters

# Return Values

Returns a string describing the type of MySQL connection in use for the connection.

# Examples

<div class="example">

<div class="title">

`mysql_get_host_info` example

</div>

```
<?php
$link = mysql_connect('localhost', 'mysql_user', 'mysql_password');
if (!$link) {
    die('Could not connect: ' . mysql_error());
}
printf("MySQL host info: %s\n", mysql_get_host_info());
?>

   
```

    MySQL host info: Localhost via UNIX socket

       

</div>

# See Also

mysql_get_client_info

mysql_get_proto_info

mysql_get_server_info
