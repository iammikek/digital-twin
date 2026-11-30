<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/mongodb/driver/writeresult/getserver.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MongoDB\Driver\WriteResult::getServer

Returns the server associated with this write result

# Description

    MongoDB\Driver\Server MongoDB\Driver\WriteResult::getServer()

Returns the `MongoDB\Driver\Server` associated with this write result. This is the server that executed the `MongoDB\Driver\BulkWrite`.

# Parameters

# Return Values

Returns the `MongoDB\Driver\Server` associated with this write result.

# Errors/Exceptions

# Examples

<div class="example">

<div class="title">

`MongoDB\Driver\WriteResult::getServer` example

</div>

```
<?php

$manager = new MongoDB\Driver\Manager;
$server = $manager->selectServer();

$bulk = new MongoDB\Driver\BulkWrite;
$bulk->insert(['x' => 1]);

$result = $server->executeBulkWrite('db.collection', $bulk);

var_dump($result->getServer() == $server);

?>

   
```

    bool(true)

       

</div>

# See Also

MongoDB\Driver\Server
