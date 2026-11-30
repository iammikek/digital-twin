<!-- Source: PHP Documentation, php/doc-en, reference/event/eventbuffer/write.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

EventBuffer::write

Write contents of the buffer to a file or socket

# Description

    int EventBuffer::write(mixed $fd, [int $howmuch])

Write contents of the buffer to a file descriptor. The buffer will be drained after the bytes have been successfully written.

# Parameters

`fd`  
Socket resource, stream or numeric file descriptor normally associated with a socket.

`howmuch`  
The maximum number of bytes to write.

# Return Values

Returns the number of bytes written, or `false` on error.

# See Also

EventBuffer::read
