<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/mongodb/driver/bulkwritecommandresult/getmodifiedcount.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MongoDB\Driver\BulkWriteCommandResult::getModifiedCount

Returns the number of existing documents updated

# Description

    int MongoDB\Driver\BulkWriteCommandResult::getModifiedCount()

If the update operation results in no change to the document (e.g. setting the value of a field to its current value), the modified count may be less than the value returned by MongoDB\Driver\BulkWriteCommandResult::getMatchedCount.

# Parameters

# Return Values

Returns the total number of existing documents updated by all operations.

# Errors/Exceptions

# Examples

<div class="example">

<div class="title">

`MongoDB\Driver\BulkWriteCommandResult::getModifiedCount` example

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

var_dump($result->getModifiedCount());

?>

   
```

    int(1)

       

</div>

# See Also

MongoDB\Driver\BulkWriteCommandResult::getMatchedCount

MongoDB\Driver\BulkWriteCommandResult::getUpdateResults

MongoDB\Driver\BulkWriteCommandResult::isAcknowledged
