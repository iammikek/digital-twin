<!-- Source: PHP Documentation, php/doc-en, reference/event/eventbuffer/readline.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

EventBuffer::readLine

Extracts a line from the front of the buffer

# Description

    string EventBuffer::readLine(int $eol_style)

Extracts a line from the front of the buffer and returns it in a newly allocated string. If there is not a whole line to read, the function returns `null`. The line terminator is not included in the copied string.

# Parameters

`eol_style`  
One of [EventBuffer:EOL\_\* constants](#eventbuffer.constants).

# Return Values

On success returns the line read from the buffer, otherwise `null`.

# See Also

EventBuffer::copyout

EventBuffer::drain

EventBuffer::pullup

EventBuffer::read

EventBuffer::appendFrom
