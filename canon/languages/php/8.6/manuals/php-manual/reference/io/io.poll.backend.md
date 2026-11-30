<!-- Source: PHP Documentation, php/doc-en, reference/io/io.poll.backend.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="enum">

The Io\Poll\Backend enum lists the polling mechanisms an `Io\Poll\Context` can use. Which of them are available depends on the operating system.

</div>

<div data-wrapper="1" role="enum">

In addition to its cases, the enum provides the Io\Poll\Backend::getAvailableBackends, Io\Poll\Backend::isAvailable and Io\Poll\Backend::supportsEdgeTriggering methods.

</div>

# Enum synopsis

<div data-wrapper="1" role="enum">

Io\Poll

</div>

<div data-wrapper="1" role="enum">

Backend

</div>

<div data-wrapper="1" role="enum">

Auto

</div>

<div data-wrapper="1" role="enum">

Selects the most suitable backend available on the platform: event ports, kqueue or epoll if one of them is available, and otherwise

</div>

<div data-wrapper="1" role="enum">

WSAPoll

</div>

<div data-wrapper="1" role="enum">

on Windows and

</div>

<div data-wrapper="1" role="enum">

poll

</div>

<div data-wrapper="1" role="enum">

elsewhere. This is the default.

</div>

<div data-wrapper="1" role="enum">

Poll

</div>

<div data-wrapper="1" role="enum">

The

</div>

<div data-wrapper="1" role="enum">

poll

</div>

<div data-wrapper="1" role="enum">

system call, available on all platforms except Windows.

</div>

<div data-wrapper="1" role="enum">

Epoll

</div>

<div data-wrapper="1" role="enum">

The

</div>

<div data-wrapper="1" role="enum">

epoll

</div>

<div data-wrapper="1" role="enum">

interface of Linux.

</div>

<div data-wrapper="1" role="enum">

Kqueue

</div>

<div data-wrapper="1" role="enum">

The

</div>

<div data-wrapper="1" role="enum">

kqueue

</div>

<div data-wrapper="1" role="enum">

interface of macOS and the BSD systems.

</div>

<div data-wrapper="1" role="enum">

EventPorts

</div>

<div data-wrapper="1" role="enum">

The event ports of Solaris and illumos.

</div>

<div data-wrapper="1" role="enum">

WSAPoll

</div>

<div data-wrapper="1" role="enum">

The

</div>

<div data-wrapper="1" role="enum">

WSAPoll

</div>

<div data-wrapper="1" role="enum">

function of Windows.

</div>

# See Also

<div data-wrapper="1" role="enum">

Io\Poll\Context::\_\_construct

</div>

<div data-wrapper="1" role="enum">

Io\Poll\Context::getBackend

</div>

<div data-wrapper="1" role="enum">

Io\Poll\Event

</div>
