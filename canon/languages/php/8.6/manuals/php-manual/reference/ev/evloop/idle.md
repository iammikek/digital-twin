<!-- Source: PHP Documentation, php/doc-en, reference/ev/evloop/idle.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

EvLoop::idle

Creates EvIdle watcher object associated with the current event loop instance

# Description

    EvIdle EvLoop::idle(callable $callback, [mixed $data = null], [int $priority = 0])

Creates EvIdle watcher object associated with the current event loop instance

# Parameters

All the parameters have the same meaning as for EvIdle::\_\_construct

# Return Values

Returns EvIdle object on success.

# See Also

EvIdle::\_\_construct
