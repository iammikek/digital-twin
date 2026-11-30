<!-- Source: PHP Documentation, php/doc-en, reference/ev/evloop/signal.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

EvLoop::signal

Creates EvSignal watcher object associated with the current event loop instance

# Description

    EvSignal EvLoop::signal(int $signum, callable $callback, [mixed $data = null], [int $priority = 0])

Creates EvSignal watcher object associated with the current event loop instance

# Parameters

All parameters have the same meaning as for EvSignal::\_\_construct

# Return Values

Returns EvSignal object on success

# See Also

EvSignal::\_\_construct
