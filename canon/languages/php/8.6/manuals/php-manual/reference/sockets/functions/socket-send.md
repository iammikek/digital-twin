<!-- Source: PHP Documentation, php/doc-en, reference/sockets/functions/socket-send.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

socket_send

Sends data to a connected socket

# Description

    int socket_send(Socket $socket, string $data, int $length, int $flags)

The function `socket_send` sends `length` bytes to the socket `socket` from `data`.

# Parameters

`socket`  
A `Socket` instance created with `socket_create` or `socket_accept`.

`data`  
A buffer containing the data that will be sent to the remote host.

`length`  
The number of bytes that will be sent to the remote host from `data`.

`flags`  
The value of `flags` can be any combination of the following flags, joined with the binary OR (`|`) operator.

|  |  |
|----|----|
| `MSG_OOB` | Send OOB (out-of-band) data. |
| `MSG_EOR` | Indicate a record mark. The sent data completes the record. |
| `MSG_EOF` | Close the sender side of the socket and include an appropriate notification of this at the end of the sent data. The sent data completes the transaction. |
| `MSG_DONTROUTE` | Bypass routing, use direct interface. |

Possible values for `flags`

# Return Values

`socket_send` returns the number of bytes sent, or `false` on error.

# Errors/Exceptions

A ValueError is thrown if `length` is negative.

# Changelog

| Version | Description |
|---------|-------------|

# See Also

`socket_sendto`
