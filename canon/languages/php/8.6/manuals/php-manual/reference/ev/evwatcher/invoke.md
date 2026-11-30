<!-- Source: PHP Documentation, php/doc-en, reference/ev/evwatcher/invoke.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

EvWatcher::invoke

Invokes the watcher callback with the given received events bit mask

# Description

    void EvWatcher::invoke(int $revents)

Invokes the watcher callback with the given received events bit mask.

# Parameters

`revents`  
Bit mask of watcher [received events](#ev.constants.watcher-revents).

# Return Values
