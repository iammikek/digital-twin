<!-- Source: PHP Documentation, php/doc-en, reference/ev/evloop/stat.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

EvLoop::stat

Creates EvStat watcher object associated with the current event loop instance

# Description

    EvStat EvLoop::stat(string $path, float $interval, callable $callback, [mixed $data = null], [int $priority = 0])

Creates EvStat watcher object associated with the current event loop instance

# Parameters

All parameters have the same meaning as for EvSignal::\_\_construct

# Return Values

Returns EvStat object on success

# See Also

EvSignal::\_\_construct
