<!-- Source: PHP Documentation, php/doc-en, reference/event/eventbufferevent/enable.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

EventBufferEvent::enable

Enable events read, write, or both on a buffer event

# Description

    bool EventBufferEvent::enable(int $events)

Enable events `Event::READ`, `Event::WRITE`, or `Event::READ` `|` `Event::WRITE` on a buffer event.

# Parameters

`events`  
`Event::READ`, `Event::WRITE`, or `Event::READ` `|` `Event::WRITE` on a buffer event.

# Return Values

# See Also

EventBufferEvent::disable
