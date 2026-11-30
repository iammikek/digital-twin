<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/mongodb/driver/server/getport.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MongoDB\Driver\Server::getPort

Returns the port on which this server is listening

# Description

    int MongoDB\Driver\Server::getPort()

Returns the port on which this server is listening.

# Parameters

# Return Values

Returns the port on which this server is listening.

# Errors/Exceptions

# Examples

<div class="example">

<div class="title">

`MongoDB\Driver\Server::getPort` example

</div>

```
<?php

$manager = new MongoDB\Driver\Manager("mongodb://localhost:27017/");
$server = $manager->selectServer();

var_dump($server->getPort());

?>

   
```

    int(27017)

       

</div>

# See Also

MongoDB\Driver\Server::getInfo

MongoDB\Driver\ServerDescription::getPort
