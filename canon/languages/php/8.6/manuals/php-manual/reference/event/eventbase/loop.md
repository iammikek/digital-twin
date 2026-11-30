<!-- Source: PHP Documentation, php/doc-en, reference/event/eventbase/loop.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

EventBase::loop

Dispatch pending events

# Description

    bool EventBase::loop([int $flags])

Wait for events to become active, and run their callbacks.

> [!WARNING]

# Parameters

`flags`  
Optional flags. One of `EventBase::LOOP_*` constants. See [EventBase constants](#eventbase.constants).

# Return Values

# See Also

EventBase::dispatch
