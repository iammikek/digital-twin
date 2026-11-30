<!-- Source: PHP Documentation, php/doc-en, reference/event/eventdnsbase/setsearchndots.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

EventDnsBase::setSearchNdots

Set the 'ndots' parameter for searches

# Description

    bool EventDnsBase::setSearchNdots(int $ndots)

Set the `'ndots'` parameter for searches. Sets the number of dots which, when found in a name, causes the first query to be without any search domain.

# Parameters

`ndots`  
The number of dots.

# Return Values
