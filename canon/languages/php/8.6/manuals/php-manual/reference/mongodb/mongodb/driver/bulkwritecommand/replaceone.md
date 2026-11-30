<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/mongodb/driver/bulkwritecommand/replaceone.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MongoDB\Driver\BulkWriteCommand::replaceOne

Add a replaceOne operation

# Description

    void MongoDB\Driver\BulkWriteCommand::replaceOne(string $namespace, array $filter, array $replacement, [array $options = null])

Add a replaceOne operation to the `MongoDB\Driver\BulkWriteCommand`. The first document matching `filter` in the collection identified by `namespace` will be replaced.

# Parameters

`replacement` (`arrayobject`)  
A replacement document.

`options`  
| Option | Type | Description | Default |
|----|----|----|----|
| hint | `stringarrayobject` | Index specification. Specify either the index name as a string or the index key pattern. If specified, then the query system will only consider plans using the hinted index. |  |
| sort | `arrayobject` | Specify which document the operation replaces if the query matches multiple documents. The first document matched by the sort order will be replaced. |  |
| upsert | `bool` | If `filter` does not match an existing document, insert a *single* document. The document will be created from `replacement`. | `false` |

options

# Return Values

# Errors/Exceptions

# Examples

<div class="example">

<div class="title">

`MongoDB\Driver\BulkWriteCommand::replaceOne` example

</div>

```
<?php

$manager = new MongoDB\Driver\Manager;

$bulk = new MongoDB\Driver\BulkWriteCommand;
$bulk->replaceOne('db.coll', ['x' => 1], ['x' => 1, 'y' => 2]);

$result = $manager->executeBulkWriteCommand($bulk);

?>

   
```

</div>

# See Also

MongoDB\Driver\BulkWriteCommand::updateOne

MongoDB\Driver\BulkWriteCommand::updateMany

MongoDB\Driver\Manager::executeBulkWriteCommand

MongoDB\Driver\BulkWriteCommandResult
