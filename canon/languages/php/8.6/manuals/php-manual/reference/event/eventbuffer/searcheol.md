<!-- Source: PHP Documentation, php/doc-en, reference/event/eventbuffer/searcheol.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

EventBuffer::searchEol

Scans the buffer for an occurrence of an end of line

# Description

    mixed EventBuffer::searchEol([int $start = -1], [int $eol_style = EventBuffer::EOL_ANY])

Scans the buffer for an occurrence of an end of line specified by `eol_style` parameter . It returns numeric position of the string, or `false` if the string was not found.

If the `start` argument is provided, it represents the position at which the search should begin; otherwise, the search is performed from the start of the string. If `end` argument provided, the search is performed between start and end buffer positions.

# Parameters

`start`  
Start search position.

`eol_style`  
One of [EventBuffer:EOL\_\* constants](#eventbuffer.constants).

# Return Values

Returns numeric position of the first occurrence of end-of-line symbol in the buffer, or `false` if not found.

# See Also

EventBuffer::search
