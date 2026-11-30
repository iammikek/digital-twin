<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/mongodb/driver/bulkwritecommandresult/isacknowledged.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MongoDB\Driver\BulkWriteCommandResult::isAcknowledged

Returns whether the write was acknowledged

# Description

    bool MongoDB\Driver\BulkWriteCommandResult::isAcknowledged()

If the write is acknowledged, other fields will be available on the `MongoDB\Driver\BulkWriteCommandResult` object.

# Parameters

# Return Values

Returns `true` if the write was acknowledged, and `false` otherwise.

# Errors/Exceptions

# Examples

<div class="example">

<div class="title">

`MongoDB\Driver\BulkWriteCommandResult::isAcknowledged` with acknowledged write concern

</div>

```
<?php

$manager = new MongoDB\Driver\Manager;

$bulk = new MongoDB\Driver\BulkWriteCommand;
$bulk->insertOne('db.coll', ['x' => 1]);

$result = $manager->executeBulkWriteCommand($bulk);

var_dump($result->isAcknowledged());

?>

   
```

    bool(true)

       

</div>

<div class="example">

<div class="title">

`MongoDB\Driver\BulkWriteCommandResult::isAcknowledged` with unacknowledged write concern

</div>

```
<?php

$manager = new MongoDB\Driver\Manager;

$bulk = new MongoDB\Driver\BulkWriteCommand(['ordered' => false]);
$bulk->insertOne('db.coll', ['x' => 1]);

$writeConcern = new MongoDB\Driver\WriteConcern(0);

$result = $manager->executeBulkWriteCommand($bulk, ['writeConcern' => $writeConcern]);

var_dump($result->isAcknowledged());

?>

   
```

    bool(false)

       

</div>

# See Also

MongoDB\Driver\WriteConcern

Write Concern reference
