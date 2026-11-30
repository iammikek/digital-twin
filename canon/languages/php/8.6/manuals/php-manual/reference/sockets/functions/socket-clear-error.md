<!-- Source: PHP Documentation, php/doc-en, reference/sockets/functions/socket-clear-error.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

socket_clear_error

Clears the error on the socket or the last error code

# Description

    void socket_clear_error([Socket $socket = null])

This function clears the error code on the given socket or the global last socket error if no socket is specified.

This function allows explicitly resetting the error code value either of a socket or of the extension global last error code. This may be useful to detect within a part of the application if an error occurred or not.

# Parameters

`socket`  
A `Socket` instance created with `socket_create`.

# Return Values

# Changelog

| Version | Description               |
|---------|---------------------------|
| 8.0.0   | `socket` is nullable now. |

# See Also

`socket_last_error`, `socket_strerror`
