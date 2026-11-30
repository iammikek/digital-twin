<!-- Source: PHP Documentation, php/doc-en, reference/mysql/functions/mysql-get-server-info.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

mysql_get_server_info

Get MySQL server info

> [!WARNING]
> <div data-wrapper="1" role="alternatives">
>
> mysqli_get_server_info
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
> PDO::ATTR_SERVER_VERSION
>
> </div>

# Description

    string mysql_get_server_info([resource $link_identifier = NULL])

Retrieves the MySQL server version.

# Parameters

# Return Values

Returns the MySQL server version on success.

# Examples

<div class="example">

<div class="title">

`mysql_get_server_info` example

</div>

```
<?php
$link = mysql_connect('localhost', 'mysql_user', 'mysql_password');
if (!$link) {
    die('Could not connect: ' . mysql_error());
}
printf("MySQL server version: %s\n", mysql_get_server_info());
?>

   
```

    MySQL server version: 4.0.1-alpha

       

</div>

# See Also

mysql_get_client_info

mysql_get_host_info

mysql_get_proto_info

phpversion
