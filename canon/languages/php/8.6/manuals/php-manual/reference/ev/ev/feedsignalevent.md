<!-- Source: PHP Documentation, php/doc-en, reference/ev/ev/feedsignalevent.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Ev::feedSignalEvent

Feed signal event into the default loop

# Description

    void Ev::feedSignalEvent(int $signum)

Feed signal event into the default loop. Ev will react to this call as if the signal specified by `signal` had occurred.

# Parameters

`signum`  
Signal number. See `signal(7)` man page for details. See also constants exported by `pcntl` extension.

# Return Values

# See Also

Ev::feedSignal
