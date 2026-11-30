<!-- Source: PHP Documentation, php/doc-en, reference/ev/evcheck/createstopped.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

EvCheck::createStopped

Create instance of a stopped EvCheck watcher

# Description

    object EvCheck::createStopped(string $callback, [string $data], [string $priority])

Create instance of a stopped EvCheck watcher

# Parameters

`callback`  
See [Watcher callbacks](#ev.watcher-callbacks).

`data`  
Custom data associated with the watcher.

`priority`  
[Watcher priority](#ev.constants.watcher-pri)

# Return Values

Returns EvCheck object on success.

# See Also

EvPrepare
