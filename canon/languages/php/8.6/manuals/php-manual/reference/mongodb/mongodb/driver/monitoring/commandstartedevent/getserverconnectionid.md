<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/mongodb/driver/monitoring/commandstartedevent/getserverconnectionid.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MongoDB\Driver\Monitoring\CommandStartedEvent::getServerConnectionId

Returns the server connection ID for the command

# Description

    int MongoDB\Driver\Monitoring\CommandStartedEvent::getServerConnectionId()

Returns the server connection ID for the command. The server connection ID is distinct from server (i.e. `MongoDB\Driver\Monitoring\CommandStartedEvent::getServer`) and is returned in the "connectionId" field of a `hello` command response MongoDB 4.2+.

# Parameters

# Return Values

Returns the server connection ID, or `null` if it is not available.

# Errors/Exceptions
