<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/mongodb/driver/bulkwritecommand/count.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MongoDB\Driver\BulkWriteCommand::count

Count number of write operations in the BulkWriteCommand

# Description

    int MongoDB\Driver\BulkWriteCommand::count()

Returns the number of write operations added to the `MongoDB\Driver\BulkWriteCommand` object.

# Parameters

# Return Values

Returns number of write operations added to the `MongoDB\Driver\BulkWriteCommand` object.

# Errors/Exceptions

# Examples

<div class="example">

<div class="title">

`MongoDB\Driver\BulkWriteCommand::count` example

</div>

```
<?php

$bulk = new MongoDB\Driver\BulkWriteCommand;
$bulk->insertOne('db.coll', ['_id' => 1, 'x' => 1]);
$bulk->insertOne('db.coll', ['_id' => 2, 'x' => 2]);
$bulk->updateOne('db.coll', ['x' => 2], ['$set' => ['x' => 1]]);
$bulk->deleteMany('db.coll', ['x' => 1]);

var_dump(count($bulk));

?>

   
```

    int(4)

       

</div>
