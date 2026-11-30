<!-- Source: PHP Documentation, php/doc-en, reference/ev/evio/createstopped.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

EvIo::createStopped

Create stopped EvIo watcher object

# Description

    EvIo EvIo::createStopped(mixed $fd, int $events, callable $callback, [mixed $data = null], [int $priority = 0])

The same as EvIo::\_\_construct, but doesn't start the watcher automatically.

# Parameters

`fd`  
The same as for EvIo::\_\_construct

`events`  
The same as for EvIo::\_\_construct

`callback`  
See [Watcher callbacks](#ev.watcher-callbacks).

`data`  
Custom data associated with the watcher.

`priority`  
[Watcher priority](#ev.constants.watcher-pri)

# Return Values

Returns EvIo object on success.

# See Also

EvIo::\_\_construct

EvLoop::io
