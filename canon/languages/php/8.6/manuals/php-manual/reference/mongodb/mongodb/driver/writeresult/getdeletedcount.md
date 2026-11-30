<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/mongodb/driver/writeresult/getdeletedcount.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MongoDB\Driver\WriteResult::getDeletedCount

Returns the number of documents deleted

# Description

    int MongoDB\Driver\WriteResult::getDeletedCount()

# Parameters

# Return Values

Returns the number of documents deleted.

# Errors/Exceptions

# Changelog

| Version | Description |
|---------|-------------|

# Examples

<div class="example">

<div class="title">

`MongoDB\Driver\WriteResult::getDeletedCount` example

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

var_dump($result->getDeletedCount());

?>

   
```

    int(1)

       

</div>

# See Also

MongoDB\Driver\WriteResult::isAcknowledged
