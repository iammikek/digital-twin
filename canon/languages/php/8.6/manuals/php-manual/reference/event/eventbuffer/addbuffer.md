<!-- Source: PHP Documentation, php/doc-en, reference/event/eventbuffer/addbuffer.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

EventBuffer::addBuffer

Move all data from a buffer provided to the current instance of EventBuffer

# Description

    bool EventBuffer::addBuffer(EventBuffer $buf)

Move all data from the buffer provided in `buf` parameter to the end of current `EventBuffer`. This is a destructive add. The data from one buffer moves into the other buffer. However, no unnecessary memory copies occur.

# Parameters

`buf`  
The source EventBuffer object.

# Return Values

# See Also

EventBuffer::add
