<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/mongodb/driver/cursorid/tostring.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MongoDB\Driver\CursorId::\_\_toString

String representation of the cursor ID

# Description

    string MongoDB\Driver\CursorId::__toString()

Returns the `string` representation of the cursor ID.

# Parameters

# Return Values

Returns the `string` representation of the cursor ID.

# Examples

<div class="example">

<div class="title">

`MongoDB\Driver\CursorId::__toString` example

</div>

```
<?php

/* In this example, we insert several documents into the collection and specify
 * a smaller batchSize to ensure that the first batch contains only a subset of
 * our results and the cursor remains open on the server. */
$manager = new MongoDB\Driver\Manager("mongodb://localhost:27017");
$query = new MongoDB\Driver\Query([], ['batchSize' => 2]);

$bulk = new MongoDB\Driver\BulkWrite;
$bulk->insert(['x' => 1]);
$bulk->insert(['x' => 2]);
$bulk->insert(['x' => 3]);
$manager->executeBulkWrite('db.collection', $bulk);

$cursor = $manager->executeQuery('db.collection', $query);
var_dump((string) $cursor->getId());

?>

   
```

    string(11) "98061641158"

       

</div>

# See Also

MongoDB\Driver\Cursor::getId
