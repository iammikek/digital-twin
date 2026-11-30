<!-- Source: PHP Documentation, php/doc-en, reference/event/eventbuffer/freeze.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

EventBuffer::freeze

Prevent calls that modify an event buffer from succeeding

# Description

    bool EventBuffer::freeze(bool $at_front)

Prevent calls that modify an event buffer from succeeding

# Parameters

`at_front`  
Whether to disable changes to the front or end of the buffer.

# Return Values

# See Also

EventBuffer::unfreeze
