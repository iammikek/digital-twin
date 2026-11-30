<!-- Source: PHP Documentation, php/doc-en, reference/sockets/functions/socket-set-option.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

socket_set_option

Sets socket options for the socket

# Description

    bool socket_set_option(Socket $socket, int $level, int $option, array $value)

The `socket_set_option` function sets the option specified by the `option` parameter, at the specified protocol `level`, to the value pointed to by the `value` parameter for the `socket`.

# Parameters

`socket`  
A `Socket` instance created with `socket_create` or `socket_accept`.

`level`  
The `level` parameter specifies the protocol level at which the option resides. For example, to set options at the socket level, a `level` parameter of `SOL_SOCKET` would be used. Other levels, such as TCP, can be used by specifying the protocol number of that level. Protocol numbers can be found by using the `getprotobyname` function.

`option`  
The available socket options are the same as those for the `socket_get_option` function.

`value`  
The option value.

# Return Values

# Changelog

| Version | Description |
|----|----|
| 8.5.0 | Now throws an exception when `MCAST_LEAVE_GROUP` or `MCAST_LEAVE_SOURCE_GROUP` is used and the value is not a valid object or array, and throws a ValueError when a multicast option is used on a socket that is not of `AF_INET` or `AF_INET6` family. |

# Examples

<div class="example">

<div class="title">

`socket_set_option` example

</div>

```
<?php
$socket = socket_create(AF_INET, SOCK_STREAM, SOL_TCP);

if (!is_resource($socket)) {
    echo 'Unable to create socket: '. socket_strerror(socket_last_error()) . PHP_EOL;
}

if (!socket_set_option($socket, SOL_SOCKET, SO_REUSEADDR, 1)) {
    echo 'Unable to set option on socket: '. socket_strerror(socket_last_error()) . PHP_EOL;
}

if (!socket_bind($socket, '127.0.0.1', 1223)) {
    echo 'Unable to bind socket: '. socket_strerror(socket_last_error()) . PHP_EOL;
}

$rval = socket_get_option($socket, SOL_SOCKET, SO_REUSEADDR);

if ($rval === false) {
    echo 'Unable to get socket option: '. socket_strerror(socket_last_error()) . PHP_EOL;
} else if ($rval !== 0) {
    echo 'SO_REUSEADDR is set on socket !' . PHP_EOL;
}
?>

    
```

</div>

# See Also

`socket_create`, `socket_bind`, `socket_strerror`, `socket_last_error`, `socket_get_option`
