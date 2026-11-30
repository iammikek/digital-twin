<!-- Source: PHP Documentation, php/doc-en, reference/event/eventhttp/setallowedmethods.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

EventHttp::setAllowedMethods

Sets which HTTP methods are supported in requests accepted by this server, and passed to user callbacks

# Description

    void EventHttp::setAllowedMethods(int $methods)

Sets which HTTP methods are supported in requests accepted by this server, and passed to user callbacks

If not supported they will generate a `"405 Method not allowed"` response.

By default this includes the following methods: `GET`, `POST`, `HEAD`, `PUT`, `DELETE`. See `EventHttpRequest::CMD_*` constants.

# Parameters

`methods`  
A bit mask of [ `EventHttpRequest::CMD_*` constants](#eventhttprequest.constants).

# Return Values
