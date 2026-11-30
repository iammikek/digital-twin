<!-- Source: PHP Documentation, php/doc-en, reference/mysql/functions/mysql-close.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

mysql_close

Close MySQL connection

> [!WARNING]
> <div data-wrapper="1" role="alternatives">
>
> mysqli_close
>
> </div>
>
> <div data-wrapper="1" role="alternatives">
>
> PDO: Assign the value of
>
> </div>
>
> <div data-wrapper="1" role="alternatives">
>
> null
>
> </div>
>
> <div data-wrapper="1" role="alternatives">
>
> to the PDO object
>
> </div>

# Description

    bool mysql_close([resource $link_identifier = NULL])

`mysql_close` closes the non-persistent connection to the MySQL server that's associated with the specified link identifier. If `link_identifier` isn't specified, the last opened link is used.

# Parameters

# Return Values

# Examples

<div class="example">

<div class="title">

`mysql_close` example

</div>

```
<?php
$link = mysql_connect('localhost', 'mysql_user', 'mysql_password');
if (!$link) {
    die('Could not connect: ' . mysql_error());
}
echo 'Connected successfully';
mysql_close($link);
?>

   
```

    Connected successfully

       

</div>

# Notes

> [!NOTE]
> `mysql_close` will not close persistent links created by `mysql_pconnect`. For additional details, see the manual page on [persistent connections](#features.persistent-connections).

# See Also

mysql_connect

mysql_free_result
