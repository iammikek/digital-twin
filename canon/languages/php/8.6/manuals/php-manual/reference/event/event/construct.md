<!-- Source: PHP Documentation, php/doc-en, reference/event/event/construct.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Event::\_\_construct

Constructs Event object

# Description

    Event::__construct(EventBase $base, mixed $fd, int $what, callable $cb, [mixed $arg = NULL])

Constructs Event object.

# Parameters

`base`  
The event base to associate with.

`fd`  
stream resource, socket resource, or numeric file descriptor. For timer events pass `-1`. For signal events pass the signal number, e.g. `SIGHUP`.

`what`  
Event flags. See [Event flags](#event.flags).

`cb`  
The event callback. See [Event callbacks](#event.callbacks).

`arg`  
Custom data. If specified, it will be passed to the callback when event triggers.

# See Also

Event::signal

Event::timer
