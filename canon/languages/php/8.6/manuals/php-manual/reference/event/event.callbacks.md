<!-- Source: PHP Documentation, php/doc-en, reference/event/event.callbacks.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Event callbacks

If a callback is registered for an event, it will be called when the event becomes active. To associate a callback with event one can pass a `callable` to either Event::\_\_construct, or Event::set, or one of the factory methods like Event::timer.

An event callback should match the following prototype:

    void callback([mixed $fd = null], [int $what], [mixed $arg = null])

`fd`  
The file descriptor, stream resource or socket associated with the event. For signal event `fd` is equal to the signal number.

`what`  
Bit mask of *all* events triggered.

`arg`  
User custom data.

Event::timer expects the callback to match the following prototype:

    void callback([mixed $arg = null])

`arg`  
User custom data.

Event::signal expects the callback to match the following prototype:

    void callback([int $signum], [mixed $arg = null])

`signum`  
The number of the triggered signal(e.g. `SIGTERM` ).

`arg`  
User custom data.
