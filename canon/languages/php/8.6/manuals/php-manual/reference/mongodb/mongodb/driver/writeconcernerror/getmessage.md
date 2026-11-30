<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/mongodb/driver/writeconcernerror/getmessage.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MongoDB\Driver\WriteConcernError::getMessage

Returns the WriteConcernError's error message

# Description

    string MongoDB\Driver\WriteConcernError::getMessage()

# Parameters

# Return Values

Returns the WriteConcernError's error message.

# Errors/Exceptions

# Examples

<div class="example">

<div class="title">

`MongoDB\Driver\WriteConcernError::getMessage` example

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
    var_dump($e->getWriteResult()->getWriteConcernError()->getMessage());
}

?>

   
```

    string(33) "waiting for replication timed out"

       

</div>

# See Also

Write Concern reference
