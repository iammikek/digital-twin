<!-- Source: PHP Documentation, php/doc-en, reference/sockets/functions/socket-set-block.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

socket_set_block

Sets blocking mode on a socket

# Description

    bool socket_set_block(Socket $socket)

The `socket_set_block` function removes the `O_NONBLOCK` flag on the socket specified by the `socket` parameter.

When an operation (e.g. receive, send, connect, accept, ...) is performed on a blocking socket, the script will pause its execution until it receives a signal or it can perform the operation.

# Parameters

`socket`  
A `Socket` instance created with `socket_create` or `socket_accept`.

# Return Values

# Changelog

| Version | Description |
|---------|-------------|

# Examples

<div class="example">

<div class="title">

`socket_set_block` example

</div>

```
<?php
$socket = socket_create_listen(1223);
socket_set_block($socket);

socket_accept($socket);
?>

    
```

This example creates a listening socket on all interfaces on port 1223 and sets the socket to `O_BLOCK` mode. `socket_accept` will hang until there is a connection to accept.

</div>

# See Also

`socket_set_nonblock`, `socket_set_option`
