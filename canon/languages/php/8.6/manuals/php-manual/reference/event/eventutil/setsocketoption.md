<!-- Source: PHP Documentation, php/doc-en, reference/event/eventutil/setsocketoption.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

EventUtil::setSocketOption

Sets socket options

# Description

    bool EventUtil::setSocketOption(mixed $socket, int $level, int $optname, mixed $optval)

Sets socket options.

# Parameters

`socket`  
Socket resource, stream, or numeric file descriptor associated with the socket.

`level`  
One of `EventUtil::SOL_*` constants. Specifies the protocol level at which the option resides. For example, to retrieve options at the socket level, a `level` parameter of `EventUtil::SOL_SOCKET` would be used. Other levels, such as TCP, can be used by specifying the protocol number of that level. Protocol numbers can be found by using the `getprotobyname` function. See [EventUtil constants](#eventutil.constants).

`optname`  
Option name(type). Has the same meaning as corresponding parameter of `socket_get_option` function. See [EventUtil constants](#eventutil.constants).

`optval`  
Accepts the same values as `optval` parameter of the `socket_get_option` function.

# Return Values

# See Also

socket_get_option

socket_set_option
