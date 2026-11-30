<!-- Source: PHP Documentation, php/doc-en, reference/event/eventbufferevent/construct.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

EventBufferEvent::\_\_construct

Constructs EventBufferEvent object

# Description

    EventBufferEvent::__construct(EventBase $base, [mixed $socket = null], [int $options = 0], [callable $readcb = null], [callable $writecb = null], [callable $eventcb = null], [mixed $arg = null])

Create a buffer event on a socket, stream or a file descriptor. Passing `null` to `socket` means that the socket should be created later, e.g. by means of EventBufferEvent::connect.

# Parameters

`base`  
Event base that should be associated with the new buffer event.

`socket`  
May be created as a stream(not necessarily by means of `sockets` extension)

`options`  
One of [EventBufferEvent::OPT\_\* constants](#eventbufferevent.constants), or `0`.

`readcb`  
Read event callback. See [About buffer event callbacks](#eventbufferevent.about.callbacks).

`writecb`  
Write event callback. See [About buffer event callbacks](#eventbufferevent.about.callbacks).

`eventcb`  
Status-change event callback. See [About buffer event callbacks](#eventbufferevent.about.callbacks).

`arg`  
A variable that will be passed to all the callbacks.

# See Also

EventBufferEvent::sslFilter

EventBufferEvent::sslSocket
