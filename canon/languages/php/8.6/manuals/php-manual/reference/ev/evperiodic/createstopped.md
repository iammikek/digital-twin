<!-- Source: PHP Documentation, php/doc-en, reference/ev/evperiodic/createstopped.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

EvPeriodic::createStopped

Create a stopped EvPeriodic watcher

# Description

    EvPeriodic EvPeriodic::createStopped(float $offset, float $interval, callable $reschedule_cb, callable $callback, [mixed $data = null], [int $priority = 0])

Create EvPeriodic object. Unlike EvPeriodic::\_\_construct this method doesn't start the watcher automatically.

# Parameters

`offset`  
See [Periodic watcher operation modes](#ev.periodic-modes)

`interval`  
See [Periodic watcher operation modes](#ev.periodic-modes)

`reschedule_cb`  
Reschedule callback. You can pass `null`. See [Periodic watcher operation modes](#ev.periodic-modes)

`callback`  
See [Watcher callbacks](#ev.watcher-callbacks).

`data`  
Custom data associated with the watcher.

`priority`  
[Watcher priority](#ev.constants.watcher-pri)

# Return Values

Returns EvPeriodic watcher object on success.

# See Also

EvPeriodic::\_\_construct

EvTimer::createStopped
