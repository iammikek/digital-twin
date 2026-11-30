<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/mongodb/driver/bulkwritecommand/insertone.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MongoDB\Driver\BulkWriteCommand::insertOne

Add an insertOne operation

# Description

    mixed MongoDB\Driver\BulkWriteCommand::insertOne(string $namespace, array $document)

Add an insertOne operation to the `MongoDB\Driver\BulkWriteCommand`. The document will be inserted into the collection identified by `namespace`.

# Parameters

`document` (`arrayobject`)  
A document to insert.

# Return Values

Returns the `_id` of the inserted document. If the `document` did not have an `_id`, the `MongoDB\BSON\ObjectId` generated for the insert will be returned.

# Errors/Exceptions

# Examples

<div class="example">

<div class="title">

`MongoDB\Driver\BulkWriteCommand::insertOne` example

</div>

```
<?php

$manager = new MongoDB\Driver\Manager;

$bulk = new MongoDB\Driver\BulkWriteCommand;

$doc1 = ['x' => 1];
$doc2 = ['_id' => 'custom-id', 'x' => 2];
$doc3 = ['_id' => new MongoDB\BSON\ObjectId('0123456789abcdef01234567'), 'x' => 3];

$id1 = $bulk->insertOne('db.coll', $doc1);
$id2 = $bulk->insertOne('db.coll', $doc2);
$id3 = $bulk->insertOne('db.coll', $doc3);

var_dump($id1, $id2, $id3);

$result = $manager->executeBulkWriteCommand($bulk);

?>

   
```

    object(MongoDB\BSON\ObjectId)#3 (1) {
      ["oid"]=>
      string(24) "67f58058d1a0aa2fd80d55d0"
    }
    string(9) "custom-id"
    object(MongoDB\BSON\ObjectId)#4 (1) {
      ["oid"]=>
      string(24) "0123456789abcdef01234567"
    }

       

</div>

# See Also

MongoDB\Driver\Manager::executeBulkWriteCommand

MongoDB\Driver\BulkWriteCommandResult

MongoDB\BSON\ObjectId
