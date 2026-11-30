<!-- Source: PHP Documentation, php/doc-en, reference/mysql/functions/mysql-client-encoding.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

mysql_client_encoding

Returns the name of the character set

> [!WARNING]
> <div data-wrapper="1" role="alternatives">
>
> mysqli_character_set_name
>
> </div>

# Description

    string mysql_client_encoding([resource $link_identifier = NULL])

Retrieves the `character_set` variable from MySQL.

# Parameters

# Return Values

Returns the default character set name for the current connection.

# Examples

<div class="example">

<div class="title">

`mysql_client_encoding` example

</div>

```
<?php
$link    = mysql_connect('localhost', 'mysql_user', 'mysql_password');
$charset = mysql_client_encoding($link);

echo "The current character set is: $charset\n";
?>

   
```

    The current character set is: latin1

       

</div>

# See Also

mysql_set_charset

mysql_real_escape_string
