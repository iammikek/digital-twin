<!-- Source: PHP Documentation, php/doc-en, reference/mysql_xdevapi/mysql_xdevapi/schema/getname.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Schema::getName

Get schema name

# Description

    string mysql_xdevapi\Schema::getName()

Get the name of the schema.

# Parameters

# Return Values

The name of the schema connected to the schema object, as a string.

# Examples

<div class="example">

<div class="title">

`mysql_xdevapi\Schema::getName` example

</div>

```
<?php
$session = mysql_xdevapi\getSession("mysqlx://user:password@localhost");
$session->sql("DROP DATABASE IF EXISTS addressbook")->execute();
$session->sql("CREATE DATABASE addressbook")->execute();

$schema  = $session->getSchema("addressbook");

// ...

var_dump($schema->getName());
?>

   
```

    string(11) "addressbook"

       

</div>
