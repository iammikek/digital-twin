<!-- Source: PHP Documentation, php/doc-en, reference/event/event/signal.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Event::signal

Constructs signal event object

# Description

    Event Event::signal(EventBase $base, int $signum, callable $cb, [mixed $arg])

Constructs signal event object. This is a straightforward method to create a signal event. Note, the generic Event::\_\_construct method can contruct signal event objects too.

# Parameters

`base`  
The associated event base object.

`signum`  
The signal number.

`cb`  
The signal event callback. See [Event callbacks](#event.callbacks).

`arg`  
Custom data. If specified, it will be passed to the callback when event triggers.

# Return Values

Returns Event object on success. Otherwise `false`.

# See Also

Constructing signal events
