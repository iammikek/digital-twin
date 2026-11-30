<!-- Source: PHP Documentation, php/doc-en, reference/event/eventhttprequest/addheader.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

EventHttpRequest::addHeader

Adds an HTTP header to the headers of the request

# Description

    bool EventHttpRequest::addHeader(string $key, string $value, int $type)

Adds an HTTP header to the headers of the request.

# Parameters

`key`  
Header name.

`value`  
Header value.

`type`  
One of [ `EventHttpRequest::*_HEADER` constants](#eventhttprequest.constants).

# Return Values

# See Also

EventHttpRequest::removeHeader
