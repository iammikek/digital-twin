<!-- Source: PHP Documentation, php/doc-en, reference/event/event/set.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Event::set

Re-configures event

# Description

    bool Event::set(EventBase $base, mixed $fd, [int $what], [callable $cb], [mixed $arg])

Re-configures event. Note, this function doesn't invoke obsolete libevent's event_set. It calls event_assign instead.

# Parameters

`base`  
The event base to associate the event with.

`fd`  
Stream resource, socket resource, or numeric file descriptor. For timer events pass `-1`. For signal events pass the signal number, e.g. `SIGHUP`.

`what`  
See [Event flags](#event.flags).

`cb`  
The event callback. See [Event callbacks](#event.callbacks).

`arg`  
Custom data associated with the event. It will be passed to the callback when the event becomes active.

# Return Values
