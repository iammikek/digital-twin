<!-- Source: PHP Documentation, php/doc-en, reference/mysql_xdevapi/mysql_xdevapi/schema/getcollections.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Schema::getCollections

Get all schema collections

# Description

    array mysql_xdevapi\Schema::getCollections()

Fetch a list of collections for this schema.

# Parameters

# Return Values

Array of all collections in this schema, where each array element value is a Collection object with the collection name as the key.

# Examples

<div class="example">

<div class="title">

`mysql_xdevapi\Schema::getCollections` example

</div>

```
<?php
$session = mysql_xdevapi\getSession("mysqlx://user:password@localhost");
$session->sql("DROP DATABASE IF EXISTS addressbook")->execute();
$session->sql("CREATE DATABASE addressbook")->execute();

$schema  = $session->getSchema("addressbook");
$collect = $schema->createCollection("people");
$collect->add('{"name": "Fred",  "age": 21, "job": "Construction"}')->execute();
$collect->add('{"name": "Wilma", "age": 23, "job": "Teacher"}')->execute();

$collections = $schema->getCollections();
var_dump($collections);
?>

   
```

    array(1) {
      ["people"]=>
      object(mysql_xdevapi\Collection)#4 (1) {
        ["name"]=>
        string(6) "people"
      }
    }

       

</div>
