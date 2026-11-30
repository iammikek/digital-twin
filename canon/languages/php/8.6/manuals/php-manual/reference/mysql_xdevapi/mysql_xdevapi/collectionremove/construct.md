<!-- Source: PHP Documentation, php/doc-en, reference/mysql_xdevapi/mysql_xdevapi/collectionremove/construct.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

CollectionRemove::\_\_construct

CollectionRemove constructor

# Description

private

mysql_xdevapi\CollectionRemove::\_\_construct

Removes collection documents and is instantiated by the mysql_xdevapi\Collection::remove method.

# Parameters

# Examples

<div class="example">

<div class="title">

`mysql_xdevapi\Collection::remove` example

</div>

```
<?php
$session = mysql_xdevapi\getSession("mysqlx://user:password@localhost");

$session->sql("DROP DATABASE IF EXISTS addressbook")->execute();
$session->sql("CREATE DATABASE addressbook")->execute();

$schema     = $session->getSchema("addressbook");
$collection = $schema->createCollection("people");

$collection->add('{"name": "Alfred", "age": 18, "job": "Butler"}')->execute();
$collection->add('{"name": "Bob",    "age": 19, "job": "Painter"}')->execute();

// Remove all painters
$collection
  ->remove("job in ('Painter')")
  ->execute();

// Remove the oldest butler
$collection
  ->remove("job in ('Butler')")
  ->sort('age desc')
  ->limit(1)
  ->execute();

// Remove record with lowest age
$collection
  ->remove('true')
  ->sort('age desc')
  ->limit(1)
  ->execute();
?>

   
```

</div>
