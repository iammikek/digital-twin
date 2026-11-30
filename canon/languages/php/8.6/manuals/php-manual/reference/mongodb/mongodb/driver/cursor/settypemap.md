<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/mongodb/driver/cursor/settypemap.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MongoDB\Driver\Cursor::setTypeMap

Sets a type map to use for BSON unserialization

# Description

    void MongoDB\Driver\Cursor::setTypeMap(array $typemap)

Sets the [type map configuration](#mongodb.persistence.typemaps) to use when unserializing the BSON results into PHP values.

# Parameters

# Return Values

# Errors/Exceptions

When iterating over the cursor, the following exceptions can also be thrown due to an incorrect type map configuration: Throws `MongoDB\Driver\Exception\InvalidArgumentException` if a class in the type map cannot be instantiated or does not implement MongoDB\BSON\Unserializable.

# Examples

<div class="example">

<div class="title">

`MongoDB\Driver\Cursor::setTypeMap` example

</div>

```
<?php

$manager = new MongoDB\Driver\Manager("mongodb://localhost:27017");

$bulk = new MongoDB\Driver\BulkWrite;
$id = $bulk->insert(['x' => 1]);
$manager->executeBulkWrite('db.collection', $bulk);

$query = new MongoDB\Driver\Query(['_id' => $id]);
$cursor = $manager->executeQuery('db.collection', $query);
$cursor->setTypeMap(['root' => 'array']);

foreach ($cursor as $document) {
    var_dump($document);
}

?>

   
```

    array(2) {
      ["_id"]=>
      object(MongoDB\BSON\ObjectId)#6 (1) {
        ["oid"]=>
        string(24) "56424fb76118fd3267180741"
      }
      ["x"]=>
      int(1)
    }

       

</div>

# See Also
