<!-- Source: PHP Documentation, php/doc-en, reference/swoole/swoole.event.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

The Swoole extension provides low-level interfaces to directly manipulate the underlying epoll/kqueue/poll/select event loop. It allows adding sockets created by other extensions or PHP's stream/socket extensions to Swoole's EventLoop.

</div>

> [!NOTE]
> The Event module is low-level, being a basic encapsulation of epoll. Users should have experience with IO multiplexing programming.

# Event Priority

<div data-wrapper="1" role="class">

1.  Signal handler callback functions set via Process::signal

2.  Timer callback functions set via Timer::tick and Timer::after

3.  Deferred execution functions set via Event::defer

4.  Periodic callback functions set via Event::cycle

</div>

# Swoole Event Socket Type

<div data-wrapper="1" role="class">

`fd` `int`  
File descriptors, including Swoole\Client-\>\$sock, Swoole\Process-\>\$pipe, or any other file descriptor (fd).

`stream resource` `resource`  
Resources created by stream_socket_client/fsockopen.

`socket resource` `resource`  
Resources created by socket_create from the sockets extension require the --enable-sockets flag during Swoole compilation.

`object` `object`  
Swoole automatically converts Swoole\Process into UnixSocket and Swoole\Client into connected client sockets at the underlying level.

</div>

# Class synopsis

<div data-wrapper="1" role="class">

Swoole\Event

</div>

<div data-wrapper="1" role="class">

Swoole\Event

</div>

<div role="class" data-wrapper="1" role="comment">

Methods

</div>
