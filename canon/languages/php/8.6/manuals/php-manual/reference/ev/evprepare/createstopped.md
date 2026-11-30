<!-- Source: PHP Documentation, php/doc-en, reference/ev/evprepare/createstopped.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

EvPrepare::createStopped

Creates a stopped instance of EvPrepare watcher

# Description

    EvPrepare EvPrepare::createStopped(callable $callback, [mixed $data = null], [int $priority = 0])

Creates a stopped instance of EvPrepare watcher. Unlike EvPrepare::\_\_construct, this method doesn't start the watcher automatically.

# Parameters

`callback`  
See [Watcher callbacks](#ev.watcher-callbacks).

`data`  
Custom data associated with the watcher.

`priority`  
[Watcher priority](#ev.constants.watcher-pri)

# Return Values

Returns EvPrepare object on success.

# See Also

EvPrepare::\_\_construct

EvWatcher::start
