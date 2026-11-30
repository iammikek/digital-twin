<!-- Source: PHP Documentation, php/doc-en, reference/ev/evstat/createstopped.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

EvStat::createStopped

Create a stopped EvStat watcher object

# Description

    void EvStat::createStopped(string $path, float $interval, callable $callback, [mixed $data = null], [int $priority = 0])

Creates EvStat watcher object, but doesn't start it automatically(unlike EvStat::\_\_construct ).

# Parameters

`path`  
The path to wait for status changes on.

`interval`  
Hint on how quickly a change is expected to be detected and should normally be specified as `0.0` to let *libev* choose a suitable value.

`callback`  
See [Watcher callbacks](#ev.watcher-callbacks).

`data`  
Custom data associated with the watcher.

`priority`  
[Watcher priority](#ev.constants.watcher-pri)

# Return Values

Returns a stopped EvStat watcher object on success.

# See Also

EvStat::\_\_construct

EvWatcher::start
