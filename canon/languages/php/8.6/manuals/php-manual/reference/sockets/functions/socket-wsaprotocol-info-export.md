<!-- Source: PHP Documentation, php/doc-en, reference/sockets/functions/socket-wsaprotocol-info-export.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

socket_wsaprotocol_info_export

Exports the WSAPROTOCOL_INFO Structure

# Description

    string socket_wsaprotocol_info_export(Socket $socket, int $process_id)

Exports the `WSAPROTOCOL_INFO` structure into shared memory and returns an identifier to be used with `socket_wsaprotocol_info_import`. The exported ID is only valid for the given `process_id`.

> [!NOTE]
> This function is available only on Windows.

# Parameters

`socket`  
A `Socket` instance.

`process_id`  
The ID of the process which will import the socket.

# Return Values

Returns an identifier to be used for the import,

# Changelog

| Version | Description |
|---------|-------------|

# See Also

socket_wsaprotocol_info_import

socket_wsaprotocol_info_release
