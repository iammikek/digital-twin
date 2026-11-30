<!-- Source: PHP Documentation, php/doc-en, reference/event/eventbuffer/expand.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

EventBuffer::expand

Reserves space in buffer

# Description

    bool EventBuffer::expand(int $len)

Alters the last chunk of memory in the buffer, or adds a new chunk, such that the buffer is now large enough to contain `len` bytes without any further allocations.

# Parameters

`len`  
The number of bytes to reserve for the buffer

# Return Values
