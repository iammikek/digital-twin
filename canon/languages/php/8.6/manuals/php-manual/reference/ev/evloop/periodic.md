<!-- Source: PHP Documentation, php/doc-en, reference/ev/evloop/periodic.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

EvLoop::periodic

Creates EvPeriodic watcher object associated with the current event loop instance

# Description

    EvPeriodic EvLoop::periodic(float $offset, float $interval, callable $callback, [mixed $data = null], [int $priority = 0])

Creates EvPeriodic watcher object associated with the current event loop instance

# Parameters

All parameters have the same meaning as for EvPeriodic::\_\_construct

# Return Values

Returns EvPeriodic object on success.

# See Also

EvPeriodic::\_\_construct
