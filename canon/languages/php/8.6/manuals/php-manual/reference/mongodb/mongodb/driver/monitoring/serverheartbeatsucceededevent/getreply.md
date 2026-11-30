<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/mongodb/driver/monitoring/serverheartbeatsucceededevent/getreply.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MongoDB\Driver\Monitoring\ServerHeartbeatSucceededEvent::getReply

Returns the heartbeat reply document

# Description

    object MongoDB\Driver\Monitoring\ServerHeartbeatSucceededEvent::getReply()

The reply document will be converted from BSON to PHP using the default [deserialization](#mongodb.persistence.deserialization) rules (e.g. BSON documents will be converted to `stdClass`).

# Parameters

# Return Values

Returns the heartbeat reply document as a `stdClass` object.

# Errors/Exceptions

# See Also
