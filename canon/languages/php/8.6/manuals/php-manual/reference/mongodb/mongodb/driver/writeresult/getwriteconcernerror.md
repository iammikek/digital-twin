<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/mongodb/driver/writeresult/getwriteconcernerror.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MongoDB\Driver\WriteResult::getWriteConcernError

Returns any write concern error that occurred

# Description

    MongoDB\Driver\WriteConcernError MongoDB\Driver\WriteResult::getWriteConcernError()

# Parameters

# Return Values

Returns a `MongoDB\Driver\WriteConcernError` if a write concern error was encountered during the write operation, and `null` otherwise.

# Errors/Exceptions

# Examples

<div class="example">

<div class="title">

`MongoDB\Driver\WriteResult::getWriteConcernError` example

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
    var_dump($e->getWriteResult()->getWriteConcernError());
}

?>

   
```

    object(MongoDB\Driver\WriteConcernError)#6 (3) {
      ["message"]=>
      string(33) "waiting for replication timed out"
      ["code"]=>
      int(64)
      ["info"]=>
      object(stdClass)#7 (1) {
        ["wtimeout"]=>
        bool(true)
      }
    }

       

</div>

# See Also

MongoDB\Driver\WriteConcern

Write Concern reference
