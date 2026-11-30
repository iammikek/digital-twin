<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/mongodb/driver/serverdescription/getroundtriptime.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MongoDB\Driver\ServerDescription::getRoundTripTime

Returns the server's round trip time in milliseconds

# Description

    int MongoDB\Driver\ServerDescription::getRoundTripTime()

Returns the server's round trip time in milliseconds. This is the client's measurement of the duration of a [hello](https://www.mongodb.com/docs/manual/reference/command/hello/) command.

# Parameters

# Return Values

Returns the server's round trip time in milliseconds.

# Errors/Exceptions

# See Also

MongoDB\Driver\Server::getLatency
