<!-- Source: PHP Documentation, php/doc-en, reference/event/eventbase/exit.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

EventBase::exit

Stop dispatching events

# Description

    bool EventBase::exit([float $timeout])

Tells event base to stop optionally after given number of seconds.

# Parameters

`timeout`  
Optional number of seconds after which the event base should stop dispatching events.

# Return Values

# See Also

EventBase::stop
