<!-- Source: PHP Documentation, php/doc-en, reference/stream/functions/stream-socket-accept.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

stream_socket_accept

Accept a connection on a socket created by

stream_socket_server

# Description

    resource stream_socket_accept(resource $socket, [float $timeout = null], [string $peer_name = null])

Accept a connection on a socket previously created by `stream_socket_server`.

# Parameters

`socket`  
The server socket to accept a connection from.

`timeout`  
Override the default socket accept timeout. Time should be given in seconds. By default, [default_socket_timeout](#ini.default-socket-timeout) is used.

`peer_name`  
Will be set to the name (address) of the client which connected, if included and available from the selected transport.

> [!NOTE]
> Can also be determined later using `stream_socket_get_name`.

# Return Values

Returns a stream to the accepted socket connection.

# Changelog

| Version | Description                |
|---------|----------------------------|
| 8.0.0   | `timeout` is now nullable. |

# Notes

> [!WARNING]
> This function should not be used with UDP server sockets. Instead, use `stream_socket_recvfrom` and `stream_socket_sendto`.

# See Also

`stream_socket_server`, `stream_socket_get_name`, `stream_set_blocking`, `stream_set_timeout`, `fgets`, `fgetss`, `fwrite`, `fclose`, `feof`, [???](#ref.curl)
