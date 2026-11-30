<!-- Source: PHP Documentation, php/doc-en, reference/event/eventbase.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

`EventBase` class represents libevent's event base structure. It holds a set of events and can poll to determine which events are active.

</div>

<div data-wrapper="1" role="class">

Each event base has a *method*, or a *backend* that it uses to determine which events are ready. The recognized methods are: `select`, `poll`, `epoll`, `kqueue`, `devpoll`, `evport` and `win32`.

</div>

<div data-wrapper="1" role="class">

To configure event base to use, or avoid specific backend `EventConfig` class can be used.

</div>

> [!WARNING]
> Do *NOT* destroy the `EventBase` object as long as resources of the associated `Event` objects are not released. Otherwise, it will lead to unpredictable results!

# Class synopsis

<div data-wrapper="1" role="class">

EventBase

</div>

<div data-wrapper="1" role="class">

final

</div>

<div data-wrapper="1" role="class">

EventBase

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

EventBase::LOOP_ONCE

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

EventBase::LOOP_NONBLOCK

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

EventBase::NOLOCK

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

EventBase::STARTUP_IOCP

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

EventBase::NO_CACHE_TIME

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

EventBase::EPOLL_USE_CHANGELIST

</div>

<div data-wrapper="1" role="class">

16

</div>

<div role="class" data-wrapper="1" role="comment">

Methods

</div>

# Predefined Constants

<div data-wrapper="1" role="class">

`EventBase::LOOP_ONCE`  
Flag used with EventBase::loop method which means: "block until libevent has an active event, then exit once all active events have had their callbacks run".

`EventBase::LOOP_NONBLOCK`  
Flag used with EventBase::loop method which means: "do not block: see which events are ready now, run the callbacks of the highest-priority ones, then exit".

`EventBase::NOLOCK`  
Configuration flag. Do not allocate a lock for the event base, even if we have locking set up".

`EventBase::STARTUP_IOCP`  
Windows-only configuration flag. Enables the IOCP dispatcher at startup.

`EventBase::NO_CACHE_TIME`  
Configuration flag. Instead of checking the current time every time the event loop is ready to run timeout callbacks, check after each timeout callback.

`EventBase::EPOLL_USE_CHANGELIST`  
If we are using the `epoll` backend, this flag says that it is safe to use Libevent's internal change-list code to batch up adds and deletes in order to try to do as few syscalls as possible.

Setting this flag can make code run faster, but it may trigger a Linux bug: it is not safe to use this flag if one has any fds cloned by dup(), or its variants. Doing so will produce strange and hard-to-diagnose bugs.

This flag can also be activated by setting the `EVENT_EPOLL_USE_CHANGELIST` environment variable.

This flag has no effect if one winds up using a backend other than `epoll`.

</div>
