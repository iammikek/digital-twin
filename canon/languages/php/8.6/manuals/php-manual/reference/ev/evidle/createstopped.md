<!-- Source: PHP Documentation, php/doc-en, reference/ev/evidle/createstopped.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

EvIdle::createStopped

Creates instance of a stopped EvIdle watcher object

# Description

    object EvIdle::createStopped(string $callback, [mixed $data], [int $priority])

The same as EvIdle::\_\_construct, but doesn't start the watcher automatically.

# Parameters

`callback`  
See [Watcher callbacks](#ev.watcher-callbacks).

`data`  
Custom data associated with the watcher.

`priority`  
[Watcher priority](#ev.constants.watcher-pri)

# Return Values

Returns EvIdle object on success.

# See Also

EvIdle::\_\_construct

EvLoop::idle
