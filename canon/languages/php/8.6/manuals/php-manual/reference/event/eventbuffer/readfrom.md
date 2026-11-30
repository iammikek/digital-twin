<!-- Source: PHP Documentation, php/doc-en, reference/event/eventbuffer/readfrom.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

EventBuffer::readFrom

Read data from a file onto the end of the buffer

# Description

    int EventBuffer::read(mixed $fd, int $howmuch)

Read data from the file specified by `fd` onto the end of the buffer.

# Parameters

`fd`  
Socket resource, stream, or numeric file descriptor.

`howmuch`  
Maximum number of bytes to read.

# Return Values

Returns the number of bytes read, or `false` on failure.

# See Also

EventBuffer::copyout

EventBuffer::drain

EventBuffer::pullup

EventBuffer::readLine

EventBuffer::appendFrom
