<!-- Source: PHP Documentation, php/doc-en, reference/event/eventhttprequest/removeheader.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

EventHttpRequest::removeHeader

Removes an HTTP header from the headers of the request

# Description

    void EventHttpRequest::removeHeader(string $key, string $type)

Removes an HTTP header from the headers of the request.

# Parameters

`key`  
The header name.

`type`  
`type` is one of `EventHttpRequest::*_HEADER` constants.

# Return Values

Removes an HTTP header from the headers of the request.

# See Also

EventHttpRequest::addHeader
