<!-- Source: PHP Documentation, php/doc-en, reference/ev/ev/now.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Ev::now

Returns the time when the last iteration of the default event loop has started

# Description

    float Ev::now()

Returns the time when the last iteration of the default event loop has started. This is the time that timers( `EvTimer` and `EvPeriodic`) are based on, and referring to it is usually faster than calling Ev::time.

# Parameters

# Return Values

Returns number of seconds(fractional) representing the time when the last iteration of the default event loop has started.

# See Also

Ev::nowUpdate
