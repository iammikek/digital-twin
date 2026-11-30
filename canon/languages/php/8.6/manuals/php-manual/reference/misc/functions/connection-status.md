<!-- Source: PHP Documentation, php/doc-en, reference/misc/functions/connection-status.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

connection_status

Returns connection status bitfield

# Description

    int connection_status()

Gets the connection status bitfield.

# Parameters

# Return Values

Returns the connection status bitfield, which can be used against the [`CONNECTION_*`](#misc.constants) constants to determine the connection status.

# See Also

`connection_aborted`, `ignore_user_abort`, [Connection Handling](#features.connection-handling) for a complete description of connection handling in PHP.
