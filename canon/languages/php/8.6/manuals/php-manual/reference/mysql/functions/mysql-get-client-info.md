<!-- Source: PHP Documentation, php/doc-en, reference/mysql/functions/mysql-get-client-info.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

mysql_get_client_info

Get MySQL client info

> [!WARNING]
> <div data-wrapper="1" role="alternatives">
>
> mysqli_get_client_info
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
> PDO::ATTR_CLIENT_VERSION
>
> </div>

# Description

    string mysql_get_client_info()

`mysql_get_client_info` returns a string that represents the client library version.

# Parameters

# Return Values

The MySQL client version.

# Examples

<div class="example">

<div class="title">

`mysql_get_client_info` example

</div>

```
<?php
printf("MySQL client info: %s\n", mysql_get_client_info());
?>

   
```

    MySQL client info: 3.23.39

       

</div>

# See Also

mysql_get_host_info

mysql_get_proto_info

mysql_get_server_info
