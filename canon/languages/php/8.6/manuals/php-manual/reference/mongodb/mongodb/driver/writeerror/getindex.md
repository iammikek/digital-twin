<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/mongodb/driver/writeerror/getindex.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MongoDB\Driver\WriteError::getIndex

Returns the index of the write operation corresponding to this WriteError

# Description

    int MongoDB\Driver\WriteError::getIndex()

# Parameters

# Return Values

Returns the index of the write operation (from `MongoDB\Driver\BulkWrite`) corresponding to this WriteError.

# Errors/Exceptions

# Examples

<div class="example">

<div class="title">

`MongoDB\Driver\WriteError::getIndex` example

</div>

```
<?php

$manager = new MongoDB\Driver\Manager;

$bulk = new MongoDB\Driver\BulkWrite;
$bulk->insert(['_id' => 1]);
$bulk->insert(['_id' => 1]);

try {
    $manager->executeBulkWrite('db.collection', $bulk);
} catch(MongoDB\Driver\Exception\BulkWriteException $e) {
    var_dump($e->getWriteResult()->getWriteErrors()[0]->getIndex());
}

?>

   
```

    int(1)

       

</div>

# See Also

MongoDB\Driver\BulkWrite
