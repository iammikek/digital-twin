<!-- Source: PHP Documentation, php/doc-en, reference/ev/evfork/createstopped.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

EvFork::createStopped

Creates a stopped instance of EvFork watcher class

# Description

    object EvFork::createStopped(string $callback, [string $data], [string $priority])

The same as EvFork::\_\_construct, but doesn't start the watcher automatically.

# Parameters

`callback`  
See [Watcher callbacks](#ev.watcher-callbacks).

`data`  
Custom data associated with the watcher.

`priority`  
[Watcher priority](#ev.constants.watcher-pri)

# Return Values

Returns EvFork(stopped) object on success.

# See Also

EvFork::\_\_construct
