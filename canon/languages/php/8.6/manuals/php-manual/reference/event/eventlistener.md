<!-- Source: PHP Documentation, php/doc-en, reference/event/eventlistener.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

Represents a connection listener.

</div>

# Class synopsis

<div data-wrapper="1" role="class">

EventListener

</div>

<div data-wrapper="1" role="class">

final

</div>

<div data-wrapper="1" role="class">

EventListener

</div>

<div role="class" data-wrapper="1" role="comment">

Constants

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

EventListener::OPT_LEAVE_SOCKETS_BLOCKING

</div>

<div data-wrapper="1" role="class">

1

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

EventListener::OPT_CLOSE_ON_FREE

</div>

<div data-wrapper="1" role="class">

2

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

EventListener::OPT_CLOSE_ON_EXEC

</div>

<div data-wrapper="1" role="class">

4

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

EventListener::OPT_REUSEABLE

</div>

<div data-wrapper="1" role="class">

8

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

EventListener::OPT_THREADSAFE

</div>

<div data-wrapper="1" role="class">

16

</div>

<div role="class" data-wrapper="1" role="comment">

Properties

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

readonly

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

fd

</div>

<div role="class" data-wrapper="1" role="comment">

Methods

</div>

# Properties

<div data-wrapper="1" role="class">

`fd`  
Numeric file descriptor of the underlying socket. (Added in `event-1.6.0` .)

</div>

# Predefined Constants

<div data-wrapper="1" role="class">

`EventListener::OPT_LEAVE_SOCKETS_BLOCKING`  
By default Libevent turns underlying file descriptors, or sockets, to non-blocking mode. This flag tells Libevent to leave them in blocking mode.

`EventListener::OPT_CLOSE_ON_FREE`  
If this option is set, the connection listener closes its underlying socket when the `EventListener` object is freed.

`EventListener::OPT_CLOSE_ON_EXEC`  
If this option is set, the connection listener sets the close-on-exec flag on the underlying listener socket. See platform documentation for `fcntl` and `FD_CLOEXEC` for more information.

`EventListener::OPT_REUSEABLE`  
By default on some platforms, once a listener socket is closed, no other socket can bind to the same port until a while has passed. Setting this option makes Libevent mark the socket as reusable, so that once it is closed, another socket can be opened to listen on the same port.

`EventListener::OPT_THREADSAFE`  
Allocate locks for the listener, so that it’s safe to use it from multiple threads.

</div>
