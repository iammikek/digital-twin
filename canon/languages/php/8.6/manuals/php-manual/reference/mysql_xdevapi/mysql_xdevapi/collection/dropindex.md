<!-- Source: PHP Documentation, php/doc-en, reference/mysql_xdevapi/mysql_xdevapi/collection/dropindex.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Collection::dropIndex

Drop collection index

# Description

    bool mysql_xdevapi\Collection::dropIndex(string $index_name)

Drop a collection index.

This operation does not yield an error if the index does not exist, but `false` is returned in that case.

# Parameters

`index_name`  
Name of collection index to drop.

# Return Values

`true` if the DROP INDEX operation succeeded, otherwise `false`.

# Examples

<div class="example">

<div class="title">

`mysql_xdevapi\Collection::dropIndex` example

</div>

```
<?php
$session = mysql_xdevapi\getSession("mysqlx://user:password@localhost");

$session->sql("DROP DATABASE IF EXISTS addressbook")->execute();
$session->sql("CREATE DATABASE addressbook")->execute();

$schema = $session->getSchema("addressbook");
$create = $schema->createCollection("people");

// ...

$collection = $schema->getCollection("people");

$collection->createIndex(
  'myindex', 
  '{"fields": [{"field": "$.name", "type": "TEXT(25)", "required": true}], "unique": false}'
);

// ...

if ($collection->dropIndex('myindex')) {
    echo "An index named 'myindex' was found, and dropped.";
}
?>

   
```

    An index named 'myindex' was found, and dropped.

       

</div>
