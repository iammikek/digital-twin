<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/mongodb/driver/exception/bulkwriteexception/getwriteresult.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MongoDB\Driver\Exception\BulkWriteException::getWriteResult

Returns the WriteResult for the failed write operation

# Description

    MongoDB\Driver\WriteResult MongoDB\Driver\Exception\BulkWriteException::getWriteResult()

Returns the `MongoDB\Driver\WriteResult` for the failed write operation. The `MongoDB\Driver\WriteResult::getWriteErrors` and `MongoDB\Driver\WriteResult::getWriteConcernError` methods may be used to get more details about the failure.

# Parameters

# Return Values

The `MongoDB\Driver\WriteResult` for the failed write operation.

# Examples

<div class="example">

<div class="title">

`MongoDB\Driver\Exception\BulkWriteException::getWriteResult` example

</div>

```
<?php

$manager = new MongoDB\Driver\Manager('mongodb://localhost');
$bulk = new MongoDB\Driver\BulkWrite;
$bulk->insert(['_id' => 1]);
$bulk->insert(['_id' => 1]);

try {
    $manager->executeBulkWrite('db.collection', $bulk);
} catch (MongoDB\Driver\Exception\BulkWriteException $e) {
    $writeResult = $e->getWriteResult();

    if ($writeConcernError = $writeResult->getWriteConcernError()) {
        var_dump($writeConcernError);
    }

    if ($writeErrors = $writeResult->getWriteErrors()) {
        var_dump($writeErrors);
    }
}

?>

   
```

    array(1) {
      [0]=>
      object(MongoDB\Driver\WriteError)#5 (4) {
        ["message"]=>
        string(70) "E11000 duplicate key error index: db.collection.$_id_ dup key: { : 1 }"
        ["code"]=>
        int(11000)
        ["index"]=>
        int(1)
        ["info"]=>
        NULL
      }
    }

       

</div>

# See Also

MongoDB\Driver\WriteResult

MongoDB\Driver\Manager::executeBulkWrite
