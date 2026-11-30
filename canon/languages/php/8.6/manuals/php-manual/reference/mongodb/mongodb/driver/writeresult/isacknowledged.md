<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/mongodb/driver/writeresult/isacknowledged.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MongoDB\Driver\WriteResult::isAcknowledged

Returns whether the write was acknowledged

# Description

    bool MongoDB\Driver\WriteResult::isAcknowledged()

If the write is acknowledged, other count fields will be available on the `MongoDB\Driver\WriteResult` object.

# Parameters

# Return Values

Returns `true` if the write was acknowledged, and `false` otherwise.

# Errors/Exceptions

# Examples

<div class="example">

<div class="title">

`MongoDB\Driver\WriteResult::isAcknowledged` with acknowledged write concern

</div>

```
<?php

$manager = new MongoDB\Driver\Manager;

$bulk = new MongoDB\Driver\BulkWrite;
$bulk->insert(['x' => 1]);

$result = $manager->executeBulkWrite('db.collection', $bulk);

var_dump($result->isAcknowledged());

?>

   
```

    bool(true)

       

</div>

<div class="example">

<div class="title">

`MongoDB\Driver\WriteResult::isAcknowledged` with unacknowledged write concern

</div>

```
<?php

$manager = new MongoDB\Driver\Manager;

$bulk = new MongoDB\Driver\BulkWrite;
$bulk->insert(['x' => 1]);

$writeConcern = new MongoDB\Driver\WriteConcern(0);

$result = $manager->executeBulkWrite('db.collection', $bulk, ['writeConcern' => $writeConcern]);

var_dump($result->isAcknowledged());

?>

   
```

    bool(false)

       

</div>

# See Also

MongoDB\Driver\WriteConcern

Write Concern reference
