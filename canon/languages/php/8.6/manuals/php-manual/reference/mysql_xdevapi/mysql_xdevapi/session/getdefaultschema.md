<!-- Source: PHP Documentation, php/doc-en, reference/mysql_xdevapi/mysql_xdevapi/session/getdefaultschema.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Session::getDefaultSchema

Get default schema name

# Description

    mysql_xdevapi\Schema mysql_xdevapi\Session::getDefaultSchema()

Retrieve the default schema that's typically set in the connection URI.

# Parameters

# Return Values

The default schema defined by the connection, or `null` if one was not set.

# Examples

<div class="example">

<div class="title">

`mysql_xdevapi\Session::getSchema` example

</div>

```
<?php
$uri = "mysqlx://testuser:testpasswd@localhost:33160/testx?ssl-mode=disabled";
$session = mysql_xdevapi\getSession($uri);

$schema = $session->getDefaultSchema();
echo $schema->getName();
?>

   
```

    testx

       

</div>
