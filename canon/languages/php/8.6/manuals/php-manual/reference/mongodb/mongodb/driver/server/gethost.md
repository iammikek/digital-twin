<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/mongodb/driver/server/gethost.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MongoDB\Driver\Server::getHost

Returns the hostname of this server

# Description

    string MongoDB\Driver\Server::getHost()

Returns the hostname of this server.

# Parameters

# Return Values

Returns the hostname of this server.

# Errors/Exceptions

# Examples

<div class="example">

<div class="title">

`MongoDB\Driver\Server::getHost` example

</div>

```
<?php

$manager = new MongoDB\Driver\Manager("mongodb://localhost:27017/");
$server = $manager->selectServer();

var_dump($server->getHost());

?>

   
```

    string(9) "localhost"

       

</div>

# See Also

MongoDB\Driver\Server::getInfo

MongoDB\Driver\ServerDescription::getHost
