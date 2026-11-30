<!-- Source: PHP Documentation, php/doc-en, reference/mysql_xdevapi/mysql_xdevapi/collection/getschema.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Collection::getSchema

Get schema object

# Description

    Schema Object mysql_xdevapi\Collection::getSchema()

Retrieve the schema object that contains the collection.

# Parameters

# Return Values

The schema object on success, or `null` if the object cannot be retrieved for the given collection.

# Examples

<div class="example">

<div class="title">

`mysql_xdevapi\Collection::getSchema` example

</div>

```
<?php
$session = mysql_xdevapi\getSession("mysqlx://user:password@localhost");

$session->sql("DROP DATABASE IF EXISTS addressbook")->execute();
$session->sql("CREATE DATABASE addressbook")->execute();

$schema     = $session->getSchema("addressbook");
$collection = $schema->createCollection("people");

var_dump($collection->getSchema());
?>

   
```

    object(mysql_xdevapi\Schema)#9 (1) {
      ["name"]=>
      string(11) "addressbook"
    }

       

</div>
