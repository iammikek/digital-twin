<!-- Source: PHP Documentation, php/doc-en, reference/event/event.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

`Event` class represents and event firing on a file descriptor being ready to read from or write to; a file descriptor becoming ready to read from or write to(edge-triggered I/O only); a timeout expiring; a signal occurring; a user-triggered event.

</div>

<div data-wrapper="1" role="class">

Every event is associated with `EventBase`. However, event will never fire until it is *added* (via Event::add ). An added event remains in *pending* state until the registered event occurs, thus turning it to *active* state. To handle events user may register a callback which is called when event becomes active. If event is configured *persistent*, it remains pending. If it is not persistent, it stops being pending when it's callback runs. Event::del method *deletes* event, thus making it non-pending. By means of Event::add method it could be added again.

</div>

# Class synopsis

<div data-wrapper="1" role="class">

Event

</div>

<div data-wrapper="1" role="class">

final

</div>

<div data-wrapper="1" role="class">

Event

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

Event::ET

</div>

<div data-wrapper="1" role="class">

32

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

Event::PERSIST

</div>

<div data-wrapper="1" role="class">

16

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

Event::READ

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

Event::WRITE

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

Event::SIGNAL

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

Event::TIMEOUT

</div>

<div data-wrapper="1" role="class">

1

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

bool

</div>

<div data-wrapper="1" role="class">

pending

</div>

<div role="class" data-wrapper="1" role="comment">

Methods

</div>

# Properties

<div data-wrapper="1" role="class">

`pending`  
Whether event is pending. See [About event persistence](#event.persistence).

</div>

# Predefined Constants

<div data-wrapper="1" role="class">

`Event::ET`  
Indicates that the event should be edge-triggered, if the underlying event base backend supports edge-triggered events. This affects the semantics of `Event::READ` and `Event::WRITE`.

`Event::PERSIST`  
Indicates that the event is persistent. See [About event persistence](#event.persistence).

`Event::READ`  
This flag indicates an event that becomes active when the provided file descriptor(usually a stream resource, or socket) is ready for reading.

`Event::WRITE`  
This flag indicates an event that becomes active when the provided file descriptor(usually a stream resource, or socket) is ready for writing.

`Event::SIGNAL`  
Used to implement signal detection. See "Constructing signal events" below.

`Event::TIMEOUT`  
This flag indicates an event that becomes active after a timeout elapses.

The `Event::TIMEOUT` flag is ignored when constructing an event: one can either set a timeout when event is *added*, or not. It is set in the `$what` argument to the callback function when a timeout has occurred.

</div>
