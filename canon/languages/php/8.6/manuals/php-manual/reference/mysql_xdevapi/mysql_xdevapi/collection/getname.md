<!-- Source: PHP Documentation, php/doc-en, reference/mysql_xdevapi/mysql_xdevapi/collection/getname.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Collection::getName

Get collection name

# Description

    string mysql_xdevapi\Collection::getName()

Retrieve the collection's name.

# Parameters

# Return Values

The collection name, as a string.

# Examples

<div class="example">

<div class="title">

`mysql_xdevapi\Collection::getName` example

</div>

```
<?php
$session = mysql_xdevapi\getSession("mysqlx://user:password@localhost");

$session->sql("DROP DATABASE IF EXISTS addressbook")->execute();
$session->sql("CREATE DATABASE addressbook")->execute();

$schema     = $session->getSchema("addressbook");
$collection = $schema->createCollection("people");


// ...

var_dump($collection->getName());
?>

   
```

    string(6) "people"

       

</div>
