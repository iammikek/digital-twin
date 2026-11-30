<!-- Source: PHP Documentation, php/doc-en, reference/mysql_xdevapi/mysql_xdevapi/session/dropschema.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Session::dropSchema

Drop a schema

# Description

    bool mysql_xdevapi\Session::dropSchema(string $schema_name)

Drop a schema (database).

# Parameters

`schema_name`  
Name of the schema to drop.

# Return Values

`true` if the schema is dropped, or `false` if it does not exist or can't be dropped.

An `E_WARNING` level error is generated if the schema does not exist.

# Examples

<div class="example">

<div class="title">

`mysql_xdevapi\Session::dropSchema` example

</div>

```
<?php
$session = mysql_xdevapi\getSession("mysqlx://user:password@localhost");
$session->dropSchema("addressbook");

$session->close();
?>

   
```

</div>
