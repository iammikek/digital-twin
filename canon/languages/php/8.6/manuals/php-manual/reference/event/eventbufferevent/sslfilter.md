<!-- Source: PHP Documentation, php/doc-en, reference/event/eventbufferevent/sslfilter.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

EventBufferEvent::sslFilter

Create a new SSL buffer event to send its data over another buffer event

# Description

    EventBufferEvent EventBufferEvent::sslFilter(EventBase $base, EventBufferEvent $underlying, EventSslContext $ctx, int $state, [int $options = 0])

Create a new SSL buffer event to send its data over another buffer event

> [!NOTE]
> This function is available only if `Event` is compiled with OpenSSL support.

# Parameters

`base`  
Associated event base.

`underlying`  
A socket buffer event to use for this SSL.

`ctx`  
Object of `EventSslContext` class.

`state`  
The current state of SSL connection: `EventBufferEvent::SSL_OPEN`, `EventBufferEvent::SSL_ACCEPTING` or `EventBufferEvent::SSL_CONNECTING`.

`options`  
One or more buffer event options.

# Return Values

Returns a new SSL `EventBufferEvent` object.

# Examples

<div class="example">

</div>

# See Also

EventBufferEvent::sslSocket
