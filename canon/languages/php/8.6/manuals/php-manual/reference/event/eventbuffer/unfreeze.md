<!-- Source: PHP Documentation, php/doc-en, reference/event/eventbuffer/unfreeze.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

EventBuffer::unfreeze

Re-enable calls that modify an event buffer

# Description

    bool EventBuffer::unfreeze(bool $at_front)

Re-enable calls that modify an event buffer.

# Parameters

`at_front`  
Whether to enable events at the front or at the end of the buffer.

# Return Values

# See Also

EventBuffer::freeze
