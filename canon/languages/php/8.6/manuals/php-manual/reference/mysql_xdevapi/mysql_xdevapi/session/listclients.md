<!-- Source: PHP Documentation, php/doc-en, reference/mysql_xdevapi/mysql_xdevapi/session/listclients.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Session::listClients

Get client list

# Description

    array mysql_xdevapi\Session::listClients()

Get a list of client connections to the session's MySQL server.

# Parameters

# Return Values

An array containing the currently logged clients. The array elements are "client_id", "user", "host", and "sql_session".

# Examples

<div class="example">

<div class="title">

`mysql_xdevapi\Session::listClients` example

</div>

```
<?php
$session = mysql_xdevapi\getSession("mysqlx://user:password@localhost");

$ids = $session->listClients();

var_dump($ids);
?>

   
```

    array(1) {
      [0]=>
      array(4) {
        ["client_id"]=>
        int(61)
        ["user"]=>
        string(4) "root"
        ["host"]=>
        string(9) "localhost"
        ["sql_session"]=>
        int(72)
      }
    }

       

</div>
