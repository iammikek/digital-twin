<!-- Source: PHP Documentation, php/doc-en, reference/sockets/functions/socket-wsaprotocol-info-release.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

socket_wsaprotocol_info_release

Releases an exported WSAPROTOCOL_INFO Structure

# Description

    bool socket_wsaprotocol_info_release(string $info_id)

Releases the shared memory corresponding to the given `info_id`.

> [!NOTE]
> This function is available only on Windows.

# Parameters

`info_id`  
The ID which has been returned by a former call to `socket_wsaprotocol_info_export`.

# Return Values

# See Also

socket_wsaprotocol_info_export
