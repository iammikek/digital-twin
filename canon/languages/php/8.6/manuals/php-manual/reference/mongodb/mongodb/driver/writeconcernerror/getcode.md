<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/mongodb/driver/writeconcernerror/getcode.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MongoDB\Driver\WriteConcernError::getCode

Returns the WriteConcernError's error code

# Description

    int MongoDB\Driver\WriteConcernError::getCode()

# Parameters

# Return Values

Returns the WriteConcernError's error code.

# Errors/Exceptions

# Examples

<div class="example">

<div class="title">

`MongoDB\Driver\WriteConcernError::getCode` example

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
    var_dump($e->getWriteResult()->getWriteConcernError()->getCode());
}

?>

   
```

    int(64)

       

</div>

# See Also

Write Concern reference
