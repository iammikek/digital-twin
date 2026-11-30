<!-- Source: PHP Documentation, php/doc-en, reference/sockets/functions/socket-write.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

socket_write

Write to a socket

# Description

    int socket_write(Socket $socket, string $data, [int $length = null])

The function `socket_write` writes to the `socket` from the given `data`.

# Parameters

`socket`  

`data`  
The buffer to be written.

`length`  
The optional parameter `length` can specify an alternate length of bytes written to the socket. If this length is greater than `data`'s length, it is silently truncated to the length of `data`.

# Return Values

Returns the number of bytes successfully written to the socket. The error code can be retrieved with `socket_last_error`. This code may be passed to `socket_strerror` to get a textual explanation of the error.

> [!NOTE]
> It is perfectly valid for `socket_write` to return zero which means no bytes have been written. Be sure to use the `===` operator to check for `false` in case of an error.

# Errors/Exceptions

A ValueError is thrown if `length` is negative.

# Changelog

| Version | Description               |
|---------|---------------------------|
| 8.0.0   | `length` is nullable now. |

# Notes

> [!NOTE]
> `socket_write` does not necessarily write all bytes from `data`. It's valid that, depending on the network buffers etc., only a certain amount of data, even one byte, is written despite `data` being longer. A loop must be used to ensure that the rest of `data` is transmitted.

# See Also

`socket_accept`, `socket_bind`, `socket_connect`, `socket_listen`, `socket_read`, `socket_strerror`
