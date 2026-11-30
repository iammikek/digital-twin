<!-- Source: PHP Documentation, php/doc-en, reference/ev/evembed/createstopped.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

EvEmbed::createStopped

Create stopped EvEmbed watcher object

# Description

    void EvEmbed::createStopped(object $other, [callable $callback], [mixed $data], [int $priority])

The same as EvEmbed::\_\_construct, but doesn't start the watcher automatically.

# Parameters

`other`  
The same as for EvEmbed::\_\_construct

`callback`  
See [Watcher callbacks](#ev.watcher-callbacks).

`data`  
Custom data associated with the watcher.

`priority`  
[Watcher priority](#ev.constants.watcher-pri)

# Return Values

Returns stopped EvEmbed object on success.

# See Also

EvEmbed::\_\_construct

Ev::embeddableBackends
