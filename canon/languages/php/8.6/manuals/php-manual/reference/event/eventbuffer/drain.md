<!-- Source: PHP Documentation, php/doc-en, reference/event/eventbuffer/drain.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

EventBuffer::drain

Removes specified number of bytes from the front of the buffer without copying it anywhere

# Description

    bool EventBuffer::drain(int $len)

Behaves as EventBuffer::read, except that it does not copy the data: it just removes it from the front of the buffer.

# Parameters

`len`  
The number of bytes to remove from the buffer.

# Return Values

# See Also

EventBuffer::read

EventBuffer::appendFrom
