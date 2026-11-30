<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/mongodb/driver/monitoring/commandfailedevent/getserver.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MongoDB\Driver\Monitoring\CommandFailedEvent::getServer

Returns the Server on which the command was executed

> [!WARNING]
> This method has been *DEPRECATED* as of extension version 1.20.0 and was removed in 2.0. Applications should use MongoDB\Driver\Monitoring\CommandFailedEvent::getHost and MongoDB\Driver\Monitoring\CommandFailedEvent::getPort instead.

# Description

    MongoDB\Driver\Server MongoDB\Driver\Monitoring\CommandFailedEvent::getServer()

Returns the `MongoDB\Driver\Server` on which the command was executed.

# Parameters

# Return Values

Returns the `MongoDB\Driver\Server` on which the command was executed.

# Errors/Exceptions

# Changelog

| Version | Description |
|---------|-------------|

# See Also

MongoDB\Driver\Monitoring\CommandStartedEvent::getServer
