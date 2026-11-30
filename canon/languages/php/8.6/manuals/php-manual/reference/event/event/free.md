<!-- Source: PHP Documentation, php/doc-en, reference/event/event/free.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Event::free

Make event non-pending and free resources allocated for this event

# Description

    void Event::free()

Removes event from the list of events monitored by libevent, and free resources allocated for the event.

> [!WARNING]
> The Event::free method currently doesn't destruct the object itself. To destruct the object completely call `unset`, or assign `null`.

# Parameters

# Return Values

# See Also

Event::\_\_construct
