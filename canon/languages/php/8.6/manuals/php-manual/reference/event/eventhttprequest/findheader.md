<!-- Source: PHP Documentation, php/doc-en, reference/event/eventhttprequest/findheader.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

EventHttpRequest::findHeader

Finds the value belonging to a header

# Description

    void EventHttpRequest::findHeader(string $key, string $type)

Finds the value belonging to a header.

# Parameters

`key`  
The header name.

`type`  
One of [ `EventHttpRequest::*_HEADER` constants](#eventhttprequest.constants).

# Return Values

Returns `null` if header not found.

# See Also

EventHttpRequest::addHeader
