<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/mongodb/driver/bulkwritecommand/deleteone.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MongoDB\Driver\BulkWriteCommand::deleteOne

Add a deleteOne operation

# Description

    void MongoDB\Driver\BulkWriteCommand::deleteOne(string $namespace, array $filter, [array $options = null])

Add a deleteOne operation to the `MongoDB\Driver\BulkWriteCommand`. The first document matching `filter` in the collection identified by `namespace` will be deleted.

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

`MongoDB\Driver\BulkWriteCommand::deleteOne` example

</div>

```
<?php

$manager = new MongoDB\Driver\Manager;

$bulk = new MongoDB\Driver\BulkWriteCommand;
$bulk->deleteOne('db.coll', ['x' => 1]);

$result = $manager->executeBulkWriteCommand($bulk);

?>

   
```

</div>

# See Also

MongoDB\Driver\BulkWriteCommand::deleteMany

MongoDB\Driver\Manager::executeBulkWriteCommand

MongoDB\Driver\BulkWriteCommandResult
