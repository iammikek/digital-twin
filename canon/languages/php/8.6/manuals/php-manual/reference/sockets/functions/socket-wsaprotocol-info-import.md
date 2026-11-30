<!-- Source: PHP Documentation, php/doc-en, reference/sockets/functions/socket-wsaprotocol-info-import.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

socket_wsaprotocol_info_import

Imports a Socket from another Process

# Description

    Socket socket_wsaprotocol_info_import(string $info_id)

Imports a socket which has formerly been exported from another process.

> [!NOTE]
> This function is available only on Windows.

# Parameters

`info_id`  
The ID which has been returned by a former call to `socket_wsaprotocol_info_export`.

# Return Values

Returns a `Socket` instance on success,

# Changelog

| Version | Description |
|----|----|
| 8.0.0 | On success, this function returns a `Socket` instance now; previously, a `resource` was returned. |

# See Also

socket_wsaprotocol_info_export
