<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/mongodb/driver/session/getserver.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MongoDB\Driver\Session::getServer

Returns the server to which this session is pinned

# Description

    MongoDB\Driver\Server MongoDB\Driver\Session::getServer()

Returns the `MongoDB\Driver\Server` to which this session is pinned. If the session is not pinned to a server, `null` will be returned.

Session pinning is primarily used for sharded transactions, as all commands within a sharded transaction must be sent to the same mongos instance. This method is intended to be used by libraries built atop the extension to allow use of a pinned server instead of invoking server selection.

# Parameters

# Return Values

Returns the `MongoDB\Driver\Server` to which this session is pinned, or `null` if the session is not pinned to any server.

# Errors/Exceptions
