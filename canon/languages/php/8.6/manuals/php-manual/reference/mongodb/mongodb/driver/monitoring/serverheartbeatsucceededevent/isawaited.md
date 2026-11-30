<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/mongodb/driver/monitoring/serverheartbeatsucceededevent/isawaited.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MongoDB\Driver\Monitoring\ServerHeartbeatSucceededEvent::isAwaited

Returns whether the heartbeat used a streaming protocol

# Description

    bool MongoDB\Driver\Monitoring\ServerHeartbeatSucceededEvent::isAwaited()

Returns whether the heartbeat used a streaming protocol. The extension does not use the streaming protocol for monitoring, so this method will always return `false`.

# Parameters

# Return Values

Returns `false`.

# Errors/Exceptions
