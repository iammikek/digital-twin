<!-- Source: PHP Documentation, php/doc-en, reference/event/eventhttprequest/getconnection.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

EventHttpRequest::getConnection

Returns EventHttpConnection object

# Description

    EventHttpConnection EventHttpRequest::closeConnection()

Returns `EventHttpConnection` object which represents HTTP connection associated with the request.

> [!WARNING]
> Libevent API allows HTTP request objects to be not bound to any HTTP connection. Therefore we can't unambiguously associate `EventHttpRequest` with `EventHttpConnection`. Thus, we construct `EventHttpConnection` object on-the-fly. Having no information about the event base, DNS base and connection-close callback, we just leave these fields unset.

EventHttpRequest::getConnection method is usually useful when we need to set up a callback on connection close. See EventHttpConnection::setCloseCallback.

# Parameters

# Return Values

Returns `EventHttpConnection` object.

# See Also

EventHttpConnection::setCloseCallback

EventHttpRequest::getBufferEvent
