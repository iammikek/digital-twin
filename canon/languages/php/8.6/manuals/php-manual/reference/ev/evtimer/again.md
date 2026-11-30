<!-- Source: PHP Documentation, php/doc-en, reference/ev/evtimer/again.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

EvTimer::again

Restarts the timer watcher

# Description

    void EvTimer::again()

This will act as if the timer timed out and restart it again if it is repeating. The exact semantics are:

1.  if the timer is pending, its pending status is cleared.

2.  if the timer is started but non-repeating, stop it (as if it timed out).

3.  if the timer is repeating, either start it if necessary (with the `repeat` value), or reset the running timer to the `repeat` value.

# Parameters

# Return Values

# See Also

EvWatcher::stop
