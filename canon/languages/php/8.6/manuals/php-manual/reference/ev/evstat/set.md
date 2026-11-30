<!-- Source: PHP Documentation, php/doc-en, reference/ev/evstat/set.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

EvStat::set

Configures the watcher

# Description

    void EvStat::set(string $path, float $interval)

Configures the watcher.

# Parameters

`path`  
The path to wait for status changes on.

`interval`  
Hint on how quickly a change is expected to be detected and should normally be specified as `0.0` to let *libev* choose a suitable value.

# Return Values
