<!-- Source: PHP Documentation, php/doc-en, reference/event/eventbufferevent/setcallbacks.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

EventBufferEvent::setCallbacks

Assigns read, write and event(status) callbacks

# Description

    void EventBufferEvent::setCallbacks(callable $readcb, callable $writecb, callable $eventcb, [mixed $arg])

Assigns read, write and event(status) callbacks.

# Parameters

`readcb`  
Read event callback. See [About buffer event callbacks](#eventbufferevent.about.callbacks).

`writecb`  
Write event callback. See [About buffer event callbacks](#eventbufferevent.about.callbacks).

`eventcb`  
Status-change event callback. See [About buffer event callbacks](#eventbufferevent.about.callbacks).

`arg`  
A variable that will be passed to all the callbacks.

# Return Values

# See Also

EventBufferEvent::\_\_construct
