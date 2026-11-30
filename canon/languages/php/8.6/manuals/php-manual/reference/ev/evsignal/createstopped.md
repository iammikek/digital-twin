<!-- Source: PHP Documentation, php/doc-en, reference/ev/evsignal/createstopped.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

EvSignal::createStopped

Create stopped EvSignal watcher object

# Description

    EvSignal EvSignal::createStopped(int $signum, callable $callback, [mixed $data = null], [int $priority = 0])

Create stopped EvSignal watcher object. Unlike EvSignal::\_\_construct, this method doesn't start the watcher automatically.

# Parameters

`signum`  
Signal number. See constants exported by *pcntl* extension. See also `signal(7)` man page.

`callback`  
See [Watcher callbacks](#ev.watcher-callbacks).

`data`  
Custom data associated with the watcher.

`priority`  
[Watcher priority](#ev.constants.watcher-pri)

# Return Values

Returns EvSignal object on success.

# See Also

EvWatcher::start

EvSignal::\_\_construct
