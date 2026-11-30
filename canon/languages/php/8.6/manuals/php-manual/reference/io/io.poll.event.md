<!-- Source: PHP Documentation, php/doc-en, reference/io/io.poll.event.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="enum">

The Io\Poll\Event enum lists the conditions an `Io\Poll\Context` can watch for and report, together with two modifiers that change how they are reported.

</div>

<div data-wrapper="1" role="enum">

A list of cases is passed to Io\Poll\Context::add, Io\Poll\Watcher::modify and Io\Poll\Watcher::modifyEvents, and returned by Io\Poll\Watcher::getWatchedEvents and Io\Poll\Watcher::getTriggeredEvents.

</div>

# Enum synopsis

<div data-wrapper="1" role="enum">

Io\Poll

</div>

<div data-wrapper="1" role="enum">

Event

</div>

<div data-wrapper="1" role="enum">

Read

</div>

<div data-wrapper="1" role="enum">

Data is available for reading. For a listening socket, a connection is ready to be accepted. This event is also reported when the end of the stream is reached, for example when the peer closed a TCP connection.

</div>

<div data-wrapper="1" role="enum">

Write

</div>

<div data-wrapper="1" role="enum">

Data can be written without blocking.

</div>

<div data-wrapper="1" role="enum">

Error

</div>

<div data-wrapper="1" role="enum">

An error occurred on the handle. This event is reported even if it was not requested.

</div>

<div data-wrapper="1" role="enum">

HangUp

</div>

<div data-wrapper="1" role="enum">

The handle was hung up, for example because the other end of a pipe or of a Unix domain socket pair was closed. This event is reported even if it was not requested.

</div>

<div data-wrapper="1" role="enum">

ReadHangUp

</div>

<div data-wrapper="1" role="enum">

The other end closed the connection or shut down its writing half. This event is only reported if it was requested, and only by

</div>

<div data-wrapper="1" role="enum">

Io\Poll\Backend::Epoll

</div>

<div data-wrapper="1" role="enum">

.

</div>

<div data-wrapper="1" role="enum">

OneShot

</div>

<div data-wrapper="1" role="enum">

A modifier: the watcher is reported once, and then stays silent until its events are set again with

</div>

<div data-wrapper="1" role="enum">

Io\Poll\Watcher::modify

</div>

<div data-wrapper="1" role="enum">

or

</div>

<div data-wrapper="1" role="enum">

Io\Poll\Watcher::modifyEvents

</div>

<div data-wrapper="1" role="enum">

.

</div>

<div data-wrapper="1" role="enum">

EdgeTriggered

</div>

<div data-wrapper="1" role="enum">

A modifier: the watcher is reported when its state changes, for example when new data arrives, instead of for as long as the condition holds. It is only supported by the backends for which

</div>

<div data-wrapper="1" role="enum">

Io\Poll\Backend::supportsEdgeTriggering

</div>

<div data-wrapper="1" role="enum">

returns

</div>

<div data-wrapper="1" role="enum">

true

</div>

<div data-wrapper="1" role="enum">

.

</div>

# Examples

<div id="enum.io-poll-event.examples.edge-triggered" class="example" role="enum">

<div class="title">

Level-triggered and edge-triggered reporting

</div>

```
<?php
use Io\Poll\Context;
use Io\Poll\Event;
use Time\Duration;

[$reader, $writer] = stream_socket_pair(STREAM_PF_UNIX, STREAM_SOCK_STREAM, STREAM_IPPROTO_IP);

// Requires a backend that supports edge triggering, see
// Io\Poll\Backend::supportsEdgeTriggering().
$context = new Context();
$context->add(new StreamPollHandle($reader), [Event::Read, Event::EdgeTriggered]);

fwrite($writer, 'ping');
var_dump(count($context->wait(Duration::fromMilliseconds(10))));

// The data was not read, but the readiness is not reported a second time.
var_dump(count($context->wait(Duration::fromMilliseconds(10))));

fwrite($writer, 'pong');
var_dump(count($context->wait(Duration::fromMilliseconds(10))));

    
```

    int(1)
    int(0)
    int(1)

        

</div>

# See Also

<div data-wrapper="1" role="enum">

Io\Poll\Context::add

</div>

<div data-wrapper="1" role="enum">

Io\Poll\Watcher::hasTriggered

</div>

<div data-wrapper="1" role="enum">

Io\Poll\Backend

</div>
