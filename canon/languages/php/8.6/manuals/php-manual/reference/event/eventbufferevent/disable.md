<!-- Source: PHP Documentation, php/doc-en, reference/event/eventbufferevent/disable.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

EventBufferEvent::disable

Disable events read, write, or both on a buffer event

# Description

    bool EventBufferEvent::disable(int $events)

Disable events `Event::READ`, `Event::WRITE`, or `Event::READ` `|` `Event::WRITE` on a buffer event.

# Parameters

`events`  

# Return Values

# See Also

EventBufferEvent::enable
