<!-- Source: PHP Documentation, php/doc-en, reference/ev/evloop/prepare.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

EvLoop::prepare

Creates EvPrepare watcher object associated with the current event loop instance

# Description

    EvPrepare EvLoop::prepare(callable $callback, [mixed $data = null], [int $priority = 0])

Creates EvPrepare watcher object associated with the current event loop instance

# Parameters

All parameters have the same meaning as for EvPrepare

# Return Values

Returns EvPrepare object on success

# See Also

EvPrepare::\_\_construct
