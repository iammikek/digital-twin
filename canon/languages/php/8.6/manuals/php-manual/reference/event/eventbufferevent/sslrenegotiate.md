<!-- Source: PHP Documentation, php/doc-en, reference/event/eventbufferevent/sslrenegotiate.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

EventBufferEvent::sslRenegotiate

Tells a bufferevent to begin SSL renegotiation

# Description

    void EventBufferEvent::sslRenegotiate()

Tells a bufferevent to begin SSL renegotiation.

> [!WARNING]
> Calling this function tells the SSL to renegotiate, and the buffer event to invoke appropriate callbacks. This is an advanced topic; this should be generally avoided unless one really knows what he/she does, especially since many SSL versions have had known security issues related to renegotiation.

# Parameters

# Return Values
