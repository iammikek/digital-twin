<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/mongodb/driver/writeerror/getmessage.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MongoDB\Driver\WriteError::getMessage

Returns the WriteError's error message

# Description

    string MongoDB\Driver\WriteError::getMessage()

# Parameters

# Return Values

Returns the WriteError's error message.

# Errors/Exceptions

# Examples

<div class="example">

<div class="title">

`MongoDB\Driver\WriteError::getMessage` example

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
    var_dump($e->getWriteResult()->getWriteErrors()[0]->getMessage());
}

?>

   
```

    string(70) "E11000 duplicate key error index: db.collection.$_id_ dup key: { : 1 }"

       

</div>
