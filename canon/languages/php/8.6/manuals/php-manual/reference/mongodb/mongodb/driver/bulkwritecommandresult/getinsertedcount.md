<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/mongodb/driver/bulkwritecommandresult/getinsertedcount.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MongoDB\Driver\BulkWriteCommandResult::getInsertedCount

Returns the number of documents inserted

# Description

    int MongoDB\Driver\BulkWriteCommandResult::getInsertedCount()

# Parameters

# Return Values

Returns the total number of documents inserted (excluding upserts) by all operations.

# Errors/Exceptions

# Examples

<div class="example">

<div class="title">

`MongoDB\Driver\BulkWriteCommandResult::getInsertedCount` example

</div>

```
<?php

$manager = new MongoDB\Driver\Manager;

$bulk = new MongoDB\Driver\BulkWriteCommand;
$bulk->insertOne('db.coll', ['x' => 1]);
$bulk->updateOne('db.coll', ['x' => 1], ['$set' => ['y' => 3]]);
$bulk->updateOne('db.coll', ['x' => 2], ['$set' => ['y' => 1]], ['upsert' => true]);
$bulk->updateOne('db.coll', ['x' => 3], ['$set' => ['y' => 2]], ['upsert' => true]);
$bulk->deleteMany('db.coll', []);

$result = $manager->executeBulkWriteCommand($bulk);

var_dump($result->getInsertedCount());

?>

   
```

    int(1)

       

</div>

# See Also

MongoDB\Driver\BulkWriteCommandResult::getInsertResults

MongoDB\Driver\BulkWriteCommandResult::isAcknowledged
