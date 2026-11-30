<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/mongodb/driver/monitoring/serverheartbeatfailedevent/getdurationmicros.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MongoDB\Driver\Monitoring\ServerHeartbeatFailedEvent::getDurationMicros

Returns the heartbeat's duration in microseconds

# Description

    int MongoDB\Driver\Monitoring\ServerHeartbeatFailedEvent::getDurationMicros()

The heartbeat's duration is a calculated value that includes the time to send the message and receive the reply from the server.

# Parameters

# Return Values

Returns the heartbeat's duration in microseconds.

# Errors/Exceptions
