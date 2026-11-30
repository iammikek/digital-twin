<!-- Source: PHP Documentation, php/doc-en, reference/ev/ev/feedsignal.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Ev::feedSignal

Feed a signal event into Ev

# Description

    void Ev::feedSignal(int $signum)

Simulates a signal receive. It is safe to call this function at any time, from any context, including signal handlers or random threads. Its main use is to customise signal handling in the process.

Unlike Ev::feedSignalEvent, this works regardless of which loop has registered the signal.

# Parameters

`signum`  
Signal number. See `signal(7)` man page for details. You can use constants exported by `pcntl` extension.

# Return Values

# See Also

Ev::feedSignalEvent
