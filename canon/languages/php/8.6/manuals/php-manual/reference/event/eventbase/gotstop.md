<!-- Source: PHP Documentation, php/doc-en, reference/event/eventbase/gotstop.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

EventBase::gotStop

Checks if the event loop was told to exit

# Description

    bool EventBase::gotStop()

Checks if the event loop was told to exit by EventBase::stop.

# Parameters

# Return Values

Returns `true`, event loop was told to stop by EventBase::stop. Otherwise `false`.

# See Also

EventBase::exit

EventBase::stop

EventBase::gotExit
