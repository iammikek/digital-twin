<!-- Source: PHP Documentation, php/doc-en, reference/event/eventbuffer/appendfrom.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

EventBuffer::appendFrom

Moves the specified number of bytes from a source buffer to the end of the current buffer

# Description

    int EventBuffer::appendFrom(EventBuffer $buf, int $len)

Moves the specified number of bytes from a source buffer to the end of the current buffer. If there are fewer number of bytes, it moves all the bytes available from the source buffer.

# Parameters

`buf`  
Source buffer.

`len`  

# Return Values

Returns the number of bytes read.

# Changelog

| Version | Description |
|----|----|
| PECL event 1.6.0 | Renamed EventBuffer::appendFrom(the old method name) to EventBuffer::appendFrom. |

# See Also

EventBuffer::copyout

EventBuffer::drain

EventBuffer::pullup

EventBuffer::readLine

EventBuffer::read
