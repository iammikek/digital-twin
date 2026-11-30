<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/mongodb/driver/monitoring/commandsucceededevent/getreply.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MongoDB\Driver\Monitoring\CommandSucceededEvent::getReply

Returns the command reply document

# Description

    object MongoDB\Driver\Monitoring\CommandSucceededEvent::getReply()

The reply document will be converted from BSON to PHP using the default [deserialization](#mongodb.persistence.deserialization) rules (e.g. BSON documents will be converted to `stdClass`).

# Parameters

# Return Values

Returns the command reply document as a `stdClass` object.

# Errors/Exceptions

# See Also
