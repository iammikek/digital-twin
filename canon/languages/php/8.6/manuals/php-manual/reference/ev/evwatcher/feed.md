<!-- Source: PHP Documentation, php/doc-en, reference/ev/evwatcher/feed.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

EvWatcher::feed

Feeds the given revents set into the event loop

# Description

    void EvWatcher::feed(int $revents)

Feeds the given revents set into the event loop, as if the specified event had happened for the watcher.

# Parameters

`revents`  
Bit mask of watcher [received events](#ev.constants.watcher-revents).

# Return Values
