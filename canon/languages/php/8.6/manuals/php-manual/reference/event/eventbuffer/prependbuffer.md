<!-- Source: PHP Documentation, php/doc-en, reference/event/eventbuffer/prependbuffer.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

EventBuffer::prependBuffer

Moves all data from source buffer to the front of current buffer

# Description

    bool EventBuffer::prependBuffer(EventBuffer $buf)

Behaves as EventBuffer::addBuffer, except that it moves data to the front of the buffer.

# Parameters

`buf`  
Source buffer.

# Return Values

# See Also

EventBuffer::add

EventBuffer::addBuffer

EventBuffer::prepend
