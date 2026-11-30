<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/mongodb/driver/bulkwritecommand/deletemany.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MongoDB\Driver\BulkWriteCommand::deleteMany

Add a deleteMany operation

# Description

    void MongoDB\Driver\BulkWriteCommand::deleteMany(string $namespace, array $filter, [array $options = null])

Add a deleteMany operation to the `MongoDB\Driver\BulkWriteCommand`. All documents matching `filter` in the collection identified by `namespace` will be deleted.

# Parameters

`options`  
| Option | Type | Description | Default |
|----|----|----|----|
| hint | `stringarrayobject` | Index specification. Specify either the index name as a string or the index key pattern. If specified, then the query system will only consider plans using the hinted index. |  |

options

# Return Values

# Errors/Exceptions

# Examples

<div class="example">

<div class="title">

`MongoDB\Driver\BulkWriteCommand::deleteMany` example

</div>

```
<?php

$manager = new MongoDB\Driver\Manager;

$bulk = new MongoDB\Driver\BulkWriteCommand;
$bulk->deleteMany('db.coll', ['x' => ['$gt' => 1]]);

$result = $manager->executeBulkWriteCommand($bulk);

?>

   
```

</div>

# See Also

MongoDB\Driver\BulkWriteCommand::deleteOne

MongoDB\Driver\Manager::executeBulkWriteCommand

MongoDB\Driver\BulkWriteCommandResult
