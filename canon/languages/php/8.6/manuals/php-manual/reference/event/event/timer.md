<!-- Source: PHP Documentation, php/doc-en, reference/event/event/timer.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Event::timer

Constructs timer event object

# Description

    Event Event::timer(EventBase $base, callable $cb, [mixed $arg])

Constructs timer event object. This is a straightforward method to create a timer event. Note, the generic Event::\_\_construct method can contruct signal event objects too.

# Parameters

`base`  
The associated event base object.

`cb`  
The signal event callback. See [Event callbacks](#event.callbacks).

`arg`  
Custom data. If specified, it will be passed to the callback when event triggers.

# Return Values

Returns Event object on success. Otherwise `false`.
