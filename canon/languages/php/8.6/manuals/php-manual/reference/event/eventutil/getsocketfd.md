<!-- Source: PHP Documentation, php/doc-en, reference/event/eventutil/getsocketfd.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

EventUtil::getSocketFd

Returns numeric file descriptor of a socket, or stream

# Description

    int EventUtil::getSocketFd(mixed $socket)

Returns numeric file descriptor of a socket or stream specified by `socket` argument just like the `Event` extension does it internally for all methods accepting socket resource or stream.

# Parameters

`socket`  
Socket resource or stream.

# Return Values

Returns numeric file descriptor of a socket, or stream. EventUtil::getSocketFd returns `false` in case if it is whether failed to recognize the type of the underlying file, or detected that the file descriptor associated with `socket` is not valid.
