<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/mongodb/driver/monitoring/commandstartedevent/getcommand.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MongoDB\Driver\Monitoring\CommandStartedEvent::getCommand

Returns the command document

# Description

    object MongoDB\Driver\Monitoring\CommandStartedEvent::getCommand()

The reply document will be converted from BSON to PHP using the default [deserialization](#mongodb.persistence.deserialization) rules (e.g. BSON documents will be converted to `stdClass`).

# Parameters

# Return Values

Returns the command document as a `stdClass` object.

# Errors/Exceptions

# See Also
