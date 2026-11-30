<!-- Source: PHP Documentation, php/doc-en, reference/event/eventhttprequest/getbufferevent.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

EventHttpRequest::getBufferEvent

Returns EventBufferEvent object

# Description

    EventBufferEvent EventHttpRequest::getBufferEvent()

Returns `EventBufferEvent` object which represents buffer event that the connection is using.

> [!WARNING]
> The reference counter of the returned object will be incremented by one to protect internal structures against premature destruction when the method is called from a user callback. So the `EventBufferEvent` object should be freed explicitly with EventBufferEvent::free method. Otherwise memory will leak.

# Parameters

# Return Values

Returns `EventBufferEvent` object.

# See Also

EventHttpRequest::getConnection
