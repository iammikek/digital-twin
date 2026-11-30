<!-- Source: PHP Documentation, php/doc-en, reference/event/event/settimer.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Event::setTimer

Re-configures timer event

# Description

    bool Event::setTimer(EventBase $base, callable $cb, [mixed $arg])

Re-configures timer event. Note, this function doesn't invoke obsolete libevent's `event_set`. It calls `event_assign` instead.

# Parameters

`base`  
The event base to associate with.

`cb`  
The timer event callback. See [Event callbacks](#event.callbacks).

`arg`  
Custom data. If specified, it will be passed to the callback when event triggers.

# Return Values

# See Also

Event::\_\_construct

Event::timer
