<!-- Source: PHP Documentation, php/doc-en, reference/ev/evloop/now.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

EvLoop::now

Returns the current "event loop time"

# Description

    float EvLoop::now()

Returns the current "event loop time", which is the time the event loop received events and started processing them. This timestamp does not change as long as callbacks are being processed, and this is also the base time used for relative timers. You can treat it as the timestamp of the event occurring(or more correctly, libev finding out about it).

# Parameters

# Return Values

Returns time of the event loop in (fractional) seconds.

# See Also

Ev::now
