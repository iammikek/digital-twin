<!-- Source: PHP Documentation, php/doc-en, reference/ev/evtimer/set.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

EvTimer::set

Configures the watcher

# Description

    void EvTimer::set(float $after, float $repeat)

Configures the watcher

# Parameters

`after`  
Configures the timer to trigger after `after` seconds.

`repeat`  
If repeat is `0.0`, then it will automatically be stopped once the timeout is reached. If it is positive, then the timer will automatically be configured to trigger again every repeat seconds later, until stopped manually.

# Return Values
