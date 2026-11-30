<!-- Source: PHP Documentation, php/doc-en, reference/event/eventbase/gotexit.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

EventBase::gotExit

Checks if the event loop was told to exit

# Description

    bool EventBase::gotExit()

Checks if the event loop was told to exit by EventBase::exit.

# Parameters

# Return Values

Returns `true`, event loop was told to exit by EventBase::exit. Otherwise `false`.

# See Also

EventBase::exit

EventBase::stop

EventBase::gotStop
