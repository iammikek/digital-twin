<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/mongodb/driver/bulkwrite/construct.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MongoDB\Driver\BulkWrite::\_\_construct

Create a new BulkWrite

# Description

    MongoDB\Driver\BulkWrite::__construct([array $options = null])

Constructs a new `MongoDB\Driver\BulkWrite`, which is a mutable object to which one or more write operations may be added. The write(s) may then be executed with MongoDB\Driver\Manager::executeBulkWrite.

# Parameters

`options` (`array`)  
<table>
<caption>options</caption>
<thead>
<tr>
<th>Option</th>
<th>Type</th>
<th>Description</th>
<th>Default</th>
</tr>
</thead>
<tbody>
<tr>
<td>bypassDocumentValidation</td>
<td><code>bool</code></td>
<td><p>If <code>true</code>, allows insert and update operations to circumvent document level validation.</p>
<p>This option is available in MongoDB 3.2+ and is ignored for older server versions, which do not support document level validation.</p></td>
<td><code>false</code></td>
</tr>
<tr>
<td>comment</td>
<td><code>mixed</code></td>
<td><p>An arbitrary comment to help trace the operation through the database profiler, currentOp output, and logs.</p>
<p>This option is available in MongoDB 4.4+ and will result in an exception at execution time if specified for an older server version.</p></td>
<td></td>
</tr>
<tr>
<td>ordered</td>
<td><code>bool</code></td>
<td>Ordered operations (<code>true</code>) are executed serially on the MongoDB server, while unordered operations (<code>false</code>) are sent to the server in an arbitrary order and may be executed in parallel.</td>
<td><code>true</code></td>
</tr>
</tbody>
</table>

# Errors/Exceptions

# Changelog

| Version             | Description                                    |
|---------------------|------------------------------------------------|
| PECL mongodb 1.14.0 | Added the `"comment"` and `"let"` options.     |
| PECL mongodb 1.1.0  | Added the `"bypassDocumentValidation"` option. |

# Examples

<div class="example">

<div class="title">

`MongoDB\Driver\BulkWrite::__construct` example

</div>

```
<?php

$bulk = new MongoDB\Driver\BulkWrite(['ordered' => true]);
$bulk->delete([]);
$bulk->insert(['_id' => 1, 'x' => 1]);
$bulk->insert(['_id' => 2, 'x' => 2]);
$bulk->update(
    ['x' => 2],
    ['$set' => ['x' => 1]],
    ['limit' => 1, 'upsert' => false]
);
$bulk->delete(['x' => 1], ['limit' => 1]);
$bulk->update(
    ['_id' => 3],
    ['$set' => ['x' => 3]],
    ['limit' => 1, 'upsert' => true]
);

$manager = new MongoDB\Driver\Manager('mongodb://localhost:27017');
$writeConcern = new MongoDB\Driver\WriteConcern(1);

try {
    $result = $manager->executeBulkWrite('db.collection', $bulk, ['writeConcern' => $writeConcern]);
} catch (MongoDB\Driver\Exception\BulkWriteException $e) {
    $result = $e->getWriteResult();

    // Check if the write concern could not be fulfilled
    if ($writeConcernError = $result->getWriteConcernError()) {
        printf("%s (%d): %s\n",
            $writeConcernError->getMessage(),
            $writeConcernError->getCode(),
            var_export($writeConcernError->getInfo(), true)
        );
    }

    // Check if any write operations did not complete at all
    foreach ($result->getWriteErrors() as $writeError) {
        printf("Operation#%d: %s (%d)\n",
            $writeError->getIndex(),
            $writeError->getMessage(),
            $writeError->getCode()
        );
    }
} catch (MongoDB\Driver\Exception\Exception $e) {
    printf("Other error: %s\n", $e->getMessage());
    exit;
}

printf("Inserted %d document(s)\n", $result->getInsertedCount());
printf("Updated  %d document(s)\n", $result->getModifiedCount());
printf("Upserted %d document(s)\n", $result->getUpsertedCount());
printf("Deleted  %d document(s)\n", $result->getDeletedCount());

?>

   
```

    Inserted 2 document(s)
    Updated  1 document(s)
    Upserted 1 document(s)
    Deleted  1 document(s)

       

</div>

# See Also

MongoDB\Driver\Manager::executeBulkWrite

MongoDB\Driver\WriteResult
