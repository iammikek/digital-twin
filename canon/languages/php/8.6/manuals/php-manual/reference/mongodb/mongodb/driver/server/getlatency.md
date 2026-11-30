<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/mongodb/driver/server/getlatency.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MongoDB\Driver\Server::getLatency

Returns the latency of this server in milliseconds

# Description

    integer MongoDB\Driver\Server::getLatency()

Returns the latency of this server in milliseconds. This is the client's measured [round trip time](https://github.com/mongodb/specifications/blob/master/source/server-discovery-and-monitoring/server-discovery-and-monitoring.md#round-trip-time) of a `hello` command.

# Parameters

# Return Values

Returns the latency of this server in milliseconds, or `null` if no latency has been measured (e.g. client is connected to a load balancer).

# Errors/Exceptions

# Changelog

| Version | Description |
|----|----|
| PECL mongodb 1.11.0 | This method will return `null` if no latency has been measured. In earlier versions, an integer was always returned and an unset value might be reported as `-1`. |

# Examples

<div class="example">

<div class="title">

`MongoDB\Driver\Server::getLatency` example

</div>

```
<?php

$manager = new MongoDB\Driver\Manager("mongodb://localhost:27017/");
$server = $manager->selectServer();

var_dump($server->getLatency());

?>

   
```

    int(592)

       

</div>

# See Also

MongoDB\Driver\Server::getInfo

MongoDB\Driver\ServerDescription::getRoundTripTime

Server Discovery and Monitoring Specification
