<!-- Source: PHP Documentation, php/doc-en, reference/event/eventbufferevent/getdnserrorstring.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

EventBufferEvent::getDnsErrorString

Returns string describing the last failed DNS lookup attempt

# Description

    string EventBufferEvent::getDnsErrorString()

Returns string describing the last failed DNS lookup attempt made by EventBufferEvent::connectHost, or an empty string, if there is no DNS error detected.

# Parameters

# Return Values

Returns a string describing DNS lookup error, or an empty string for no error.

# See Also

EventBufferEvent::connectHost
