<!-- Source: PHP Documentation, php/doc-en, reference/event/eventbufferevent/close.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

EventBufferEvent::close

Closes file descriptor associated with the current buffer event

# Description

    void EventBufferEvent::close()

Closes file descriptor associated with the current buffer event.

This method may be used in cases when the `EventBufferEvent::OPT_CLOSE_ON_FREE` option is not appropriate.

# Parameters

# Return Values
