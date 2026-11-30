<!-- Source: PHP Documentation, php/doc-en, reference/ev/evloop/io.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

EvLoop::io

Create EvIo watcher object associated with the current event loop instance

# Description

    EvIo EvLoop::io(mixed $fd, int $events, callable $callback, [mixed $data = null], [int $priority = 0])

Create EvIo watcher object associated with the current event loop instance.

# Parameters

All parameters have the same meaning as for EvIo::\_\_construct

# Return Values

Returns EvIo object on success.

# See Also

EvIo::\_\_construct
