<!-- Source: PHP Documentation, php/doc-en, reference/ev/evloop/loopfork.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

EvLoop::loopFork

Must be called after a fork

# Description

    void EvLoop::loopFork()

Must be called after a *fork* in the child, before entering or continuing the event loop. An alternative is to use `Ev::FLAG_FORKCHECK` which calls this function automatically, at some performance loss (refer to the [libev documentation](http://pod.tst.eu/http://cvs.schmorp.de/libev/ev.pod#FUNCTIONS_CONTROLLING_EVENT_LOOPS) ).

# Parameters

# Return Values
