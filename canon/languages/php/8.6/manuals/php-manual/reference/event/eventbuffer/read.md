<!-- Source: PHP Documentation, php/doc-en, reference/event/eventbuffer/read.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

EventBuffer::read

Read data from an evbuffer and drain the bytes read

# Description

    string EventBuffer::read(int $max_bytes)

Read the first `max_bytes` from the buffer and drain the bytes read. If more `max_bytes` are requested than are available in the buffer, it only extracts as many bytes as available.

# Parameters

`max_bytes`  
Maximum number of bytes to read from the buffer.

# Return Values

Returns string read, or `false` on failure.

# Changelog

| Version | Description |
|----|----|
| PECL event 1.6.0 | Renamed EventBuffer::read(the old method name) to EventBuffer::read. EventBuffer::read now takes only `max_bytes` argument; returns string instead of integer. |

# See Also

EventBuffer::copyout

EventBuffer::drain

EventBuffer::pullup

EventBuffer::readLine

EventBuffer::appendFrom
