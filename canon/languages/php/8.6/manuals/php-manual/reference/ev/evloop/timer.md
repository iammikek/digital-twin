<!-- Source: PHP Documentation, php/doc-en, reference/ev/evloop/timer.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

EvLoop::timer

Creates EvTimer watcher object associated with the current event loop instance

# Description

    EvTimer EvLoop::timer(float $after, float $repeat, callable $callback, [mixed $data = null], [int $priority = 0])

Creates EvTimer watcher object associated with the current event loop instance

# Parameters

All parameters have the same meaning as for EvTimer::\_\_construct

# Return Values

Returns EvTimer object on success

# See Also

EvTimer::\_\_construct
