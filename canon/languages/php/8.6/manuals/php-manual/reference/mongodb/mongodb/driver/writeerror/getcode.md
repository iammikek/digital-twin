<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/mongodb/driver/writeerror/getcode.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MongoDB\Driver\WriteError::getCode

Returns the WriteError's error code

# Description

    int MongoDB\Driver\WriteError::getCode()

# Parameters

# Return Values

Returns the WriteError's error code.

# Errors/Exceptions

# Examples

<div class="example">

<div class="title">

`MongoDB\Driver\WriteError::getCode` example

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
    var_dump($e->getWriteResult()->getWriteErrors()[0]->getCode());
}

?>

   
```

    int(11000)

       

</div>
