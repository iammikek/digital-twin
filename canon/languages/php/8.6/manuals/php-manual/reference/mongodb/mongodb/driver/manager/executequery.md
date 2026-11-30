<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/mongodb/driver/manager/executequery.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MongoDB\Driver\Manager::executeQuery

Execute a database query

# Description

    MongoDB\Driver\Cursor MongoDB\Driver\Manager::executeQuery(string $namespace, MongoDB\Driver\Query $query, [array $options = null])

Selects a server according to the `"readPreference"` option and executes the query on that server.

Default values for the `"readPreference"` option and Query's `"readConcern"` option will be inferred from an active transaction (indicated by the `"session"` option), followed by the [connection URI](#mongodb-driver-manager.construct-uri).

# Parameters

`options`  
| Option | Type | Description |
|--------|------|-------------|

options

# Return Values

# Errors/Exceptions

Throws

MongoDB\Driver\Exception\RuntimeException

on other errors (e.g. invalid query operators).

# Changelog

| Version | Description |
|----|----|
| PECL mongodb 2.0.0 | The `options` parameter no longer accepts a `MongoDB\Driver\ReadPreference` instance. |
| PECL mongodb 1.21.0 | Passing a `MongoDB\Driver\ReadPreference` object as `options` is deprecated and will be removed in 2.0. |
| PECL mongodb 1.4.0 | The third parameter is now an `options` array. For backwards compatibility, this parameter will still accept a `MongoDB\Driver\ReadPreference` object. |

# Examples

<div class="example">

<div class="title">

`MongoDB\Driver\Manager::executeQuery` example

</div>

```
<?php

$manager = new MongoDB\Driver\Manager("mongodb://localhost:27017");

$bulk = new MongoDB\Driver\BulkWrite;
$bulk->insert(['x' => 1]);
$bulk->insert(['x' => 2]);
$bulk->insert(['x' => 3]);
$manager->executeBulkWrite('db.collection', $bulk);

$filter = ['x' => ['$gt' => 1]];
$options = [
    'projection' => ['_id' => 0],
    'sort' => ['x' => -1],
];

$query = new MongoDB\Driver\Query($filter, $options);
$cursor = $manager->executeQuery('db.collection', $query);

foreach ($cursor as $document) {
    var_dump($document);
}

?>

   
```

    object(stdClass)#6 (1) {
      ["x"]=>
      int(3)
    }
    object(stdClass)#7 (1) {
      ["x"]=>
      int(2)
    }

       

</div>

<div class="example">

<div class="title">

Limiting execution time for a query

</div>

The `"maxTimeMS"` `MongoDB\Driver\Query` option may be used to limit the execution time of a query. Note that this time limit is enforced on the server side and does not take network latency into account. See [Terminate Running Operations](https://www.mongodb.com/docs/manual/tutorial/terminate-running-operations/#maxtimems) in the MongoDB manual for more information.

```
<?php

$manager = new MongoDB\Driver\Manager('mongodb://localhost:27017');

$filter = ['x' => ['$gt' => 1]];
$options = [
    'maxTimeMS' => 1000,
];

$query = new MongoDB\Driver\Query($filter, $options);
$cursor = $manager->executeQuery('db.collection', $query);

foreach ($cursor as $document) {
    var_dump($document);
}

?>

   
```

If the query fails to complete after one second of execution time on the server, a `MongoDB\Driver\Exception\ExecutionTimeoutException` will be thrown.

</div>

# See Also

MongoDB\Driver\Cursor

MongoDB\Driver\Query

MongoDB\Driver\ReadPreference

MongoDB\Driver\Server::executeQuery
