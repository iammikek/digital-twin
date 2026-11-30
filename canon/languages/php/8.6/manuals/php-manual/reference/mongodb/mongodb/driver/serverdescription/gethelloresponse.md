<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/mongodb/driver/serverdescription/gethelloresponse.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MongoDB\Driver\ServerDescription::getHelloResponse

Returns the server's most recent "hello" response

# Description

    array MongoDB\Driver\ServerDescription::getHelloResponse()

Returns an array of information describing the server. This array is derived from the most recent (at the time the `MongoDB\Driver\ServerDescription` was constructed) [hello](https://www.mongodb.com/docs/manual/reference/command/hello/) command response obtained through [server monitoring](https://github.com/mongodb/specifications/blob/master/source/server-discovery-and-monitoring/server-discovery-and-monitoring.md).

> [!NOTE]
> When the driver is connected to a load balancer, this method will return an empty array since load balancers are not monitored. This is in contrast to `MongoDB\Driver\Server::getInfo`, which would return the backing server's [hello](https://www.mongodb.com/docs/manual/reference/command/hello/) command response from the initial connection handshake.

# Parameters

# Return Values

Returns an array of information describing this server.

# Errors/Exceptions

# See Also

MongoDB\Driver\Server::getInfo

hello

command in the MongoDB manual

Server Discovery and Monitoring Specification
