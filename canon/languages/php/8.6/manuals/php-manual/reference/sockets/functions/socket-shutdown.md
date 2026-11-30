<!-- Source: PHP Documentation, php/doc-en, reference/sockets/functions/socket-shutdown.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

socket_shutdown

Shuts down a socket for receiving, sending, or both

# Description

    bool socket_shutdown(Socket $socket, [int $mode = 2])

The `socket_shutdown` function allows you to stop incoming, outgoing or all data (the default) from being sent through the `socket`

> [!NOTE]
> The associated buffer, or buffers, may or may not be emptied.

# Parameters

`socket`  
A `Socket` instance created with `socket_create`.

`mode`  
The value of `mode` can be one of the following:

|     |                                     |
|-----|-------------------------------------|
| `0` | Shutdown socket reading             |
| `1` | Shutdown socket writing             |
| `2` | Shutdown socket reading and writing |

possible values for `mode`

# Return Values

# Changelog

| Version | Description |
|---------|-------------|
