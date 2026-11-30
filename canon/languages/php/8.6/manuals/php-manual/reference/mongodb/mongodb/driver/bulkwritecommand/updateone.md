<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/mongodb/driver/bulkwritecommand/updateone.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MongoDB\Driver\BulkWriteCommand::updateOne

Add an updateOne operation

# Description

    void MongoDB\Driver\BulkWriteCommand::updateOne(string $namespace, array $filter, array $update, [array $options = null])

Add an updateOne operation to the `MongoDB\Driver\BulkWriteCommand`. The first document matching `filter` in the collection identified by `namespace` will be updated.

# Parameters

`update` (`arrayobject`)  
A document containing either update operators (e.g. `$set`) or an [aggregation pipeline](https://www.mongodb.com/docs/manual/reference/command/update/#update-with-an-aggregation-pipeline).

`options`  
| Option | Type | Description | Default |
|----|----|----|----|
| arrayFilters | `array` | An array of filter documents that determines which array elements to modify for an update operation on an array field. See [Specify arrayFilters for Array Update Operations](https://www.mongodb.com/docs/manual/reference/command/update/#update-command-arrayfilters) in the MongoDB manual for more information. |  |
| hint | `stringarrayobject` | Index specification. Specify either the index name as a string or the index key pattern. If specified, then the query system will only consider plans using the hinted index. |  |
| sort | `arrayobject` | Specify which document the operation updates if the query matches multiple documents. The first document matched by the sort order will be updated. |  |
| upsert | `bool` | If `filter` does not match an existing document, insert a *single* document. The document will be created by applying operators in `update` to any field values in `filter`. | `false` |

options

# Return Values

# Errors/Exceptions

# Examples

<div class="example">

<div class="title">

`MongoDB\Driver\BulkWriteCommand::updateOne` example

</div>

```
<?php

$manager = new MongoDB\Driver\Manager;

$bulk = new MongoDB\Driver\BulkWriteCommand;
$bulk->updateOne('db.coll', ['x' => 1], ['$set' => ['y' => 2]]);

$result = $manager->executeBulkWriteCommand($bulk);

?>

   
```

</div>

# See Also

MongoDB\Driver\BulkWriteCommand::replaceOne

MongoDB\Driver\BulkWriteCommand::updateMany

MongoDB\Driver\Manager::executeBulkWriteCommand

MongoDB\Driver\BulkWriteCommandResult
