<!-- Source: PHP Documentation, php/doc-en, reference/ev/evloop/fork.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

EvLoop::fork

Creates EvFork watcher object associated with the current event loop instance

# Description

    EvFork EvLoop::fork(callable $callback, [mixed $data = null], [int $priority = 0])

Creates EvFork watcher object associated with the current event loop instance

# Parameters

All parameters have the same meaning as for EvFork::\_\_construct

# Return Values

Returns EvFork object on success.

# See Also

EvFork::\_\_construct
