<!-- Source: PHP Documentation, php/doc-en, reference/ev/evloop/child.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

EvLoop::child

Creates EvChild object associated with the current event loop

# Description

    EvChild EvLoop::child(string $pid, string $trace, string $callback, [string $data], [string $priority])

Creates EvChild object associated with the current event loop.

# Parameters

All parameters have the same meaning as for EvChild::\_\_construct

# Return Values

Returns EvChild object on success.

# See Also

EvChild::\_\_construct
