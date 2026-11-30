<!-- Source: PHP Documentation, php/doc-en, reference/ev/evchild/createstopped.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

EvChild::createStopped

Create instance of a stopped EvChild watcher

# Description

    object EvChild::createStopped(int $pid, bool $trace, callable $callback, [mixed $data], [int $priority])

The same as EvChild::\_\_construct, but doesn't start the watcher automatically.

# Parameters

`pid`  
The same as for EvChild::\_\_construct

`trace`  
The same as for EvChild::\_\_construct

`callback`  
See [Watcher callbacks](#ev.watcher-callbacks).

`data`  
Custom data associated with the watcher.

`priority`  
[Watcher priority](#ev.constants.watcher-pri)

# Return Values

# See Also

EvChild::\_\_construct

EvLoop::child
