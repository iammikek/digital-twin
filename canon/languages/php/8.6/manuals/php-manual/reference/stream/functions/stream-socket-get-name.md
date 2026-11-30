<!-- Source: PHP Documentation, php/doc-en, reference/stream/functions/stream-socket-get-name.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

stream_socket_get_name

Retrieve the name of the local or remote sockets

# Description

    string stream_socket_get_name(resource $socket, bool $remote)

Returns the local or remote name of a given socket connection.

# Parameters

`socket`  
The socket to get the name of.

`remote`  
If set to `true` the `remote` socket name will be returned, if set to `false` the `local` socket name will be returned.

# Return Values

The name of the socket,.

# See Also

`stream_socket_accept`
