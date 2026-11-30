<!-- Source: PHP Documentation, php/doc-en, reference/event/eventbase/free.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

EventBase::free

Free resources allocated for this event base

# Description

    void EventBase::free()

Deallocates resources allocated by libevent for the `EventBase` object.

> [!WARNING]
> The EventBase::free method doesn't destruct the object itself. To destruct the object completely call `unset`, or assign `null`.
>
> This method does not deallocate or detach any of the events that are currently associated with the `EventBase` object, or close any of their sockets - beware.

# Parameters

# Return Values

# See Also

EventBase::\_\_construct
