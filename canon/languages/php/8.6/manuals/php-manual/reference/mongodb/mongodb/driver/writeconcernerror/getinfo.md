<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/mongodb/driver/writeconcernerror/getinfo.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MongoDB\Driver\WriteConcernError::getInfo

Returns metadata document for the WriteConcernError

# Description

    object MongoDB\Driver\WriteConcernError::getInfo()

# Parameters

# Return Values

Returns the metadata document for the WriteConcernError, or `null` if no metadata is available.

# Errors/Exceptions

# Examples

<div class="example">

<div class="title">

`MongoDB\Driver\WriteConcernError::getInfo` example

</div>

```
<?php

$manager = new MongoDB\Driver\Manager("mongodb://rs1.example.com,rs2.example.com/?replicaSet=myReplicaSet");

$bulk = new MongoDB\Driver\BulkWrite;
$bulk->insert(['x' => 1]);

$writeConcern = new MongoDB\Driver\WriteConcern(2, 1);

try {
    $manager->executeBulkWrite('db.collection', $bulk, ['writeConcern' => $writeConcern]);
} catch(MongoDB\Driver\Exception\BulkWriteException $e) {
    var_dump($e->getWriteResult()->getWriteConcernError()->getInfo());
}

?>

   
```

    object(stdClass)#1 (1) {
      ["wtimeout"]=>
      bool(true)
    }

       

</div>

# See Also

Write Concern reference
