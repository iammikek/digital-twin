<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/mongodb/driver/writeresult/getmodifiedcount.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MongoDB\Driver\WriteResult::getModifiedCount

Returns the number of existing documents updated

# Description

    int MongoDB\Driver\WriteResult::getModifiedCount()

If the update operation results in no change to the document (e.g. setting the value of a field to its current value), the modified count may be less than the value returned by MongoDB\Driver\WriteResult::getMatchedCount.

# Parameters

# Return Values

Returns the number of existing documents updated.

# Errors/Exceptions

# Changelog

| Version | Description |
|---------|-------------|

# Examples

<div class="example">

<div class="title">

`MongoDB\Driver\WriteResult::getModifiedCount` example

</div>

```
<?php

$manager = new MongoDB\Driver\Manager;

$bulk = new MongoDB\Driver\BulkWrite;
$bulk->insert(['x' => 1]);
$bulk->update(['x' => 1], ['$set' => ['y' => 3]]);
$bulk->update(['x' => 2], ['$set' => ['y' => 1]], ['upsert' => true]);
$bulk->update(['x' => 3], ['$set' => ['y' => 2]], ['upsert' => true]);
$bulk->delete(['x' => 1]);

$result = $manager->executeBulkWrite('db.collection', $bulk);

var_dump($result->getModifiedCount());

?>

   
```

    int(1)

       

</div>

# See Also

MongoDB\Driver\WriteResult::getMatchedCount

MongoDB\Driver\WriteResult::isAcknowledged
