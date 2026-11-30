<!-- Source: PHP Documentation, php/doc-en, reference/event/eventbase/gettimeofdaycached.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

EventBase::getTimeOfDayCached

Returns the current event base time

# Description

    float EventBase::getTimeOfDayCached()

On success returns the current time(as returned by `gettimeofday()` ), looking at the cached value in *base* if possible, and calling `gettimeofday()` or `clock_gettime()` as appropriate if there is no cached time.

# Parameters

# Return Values

Returns the current *event base* time. On failure returns `null`.
