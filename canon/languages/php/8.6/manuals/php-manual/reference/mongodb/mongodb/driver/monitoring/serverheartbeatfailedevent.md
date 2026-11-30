<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/mongodb/driver/monitoring/serverheartbeatfailedevent.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

The `MongoDB\Driver\Monitoring\ServerHeartbeatFailedEvent` class encapsulates information about a failed server heartbeat (i.e. [hello](https://www.mongodb.com/docs/manual/reference/command/hello/) command issued through [server monitoring](https://github.com/mongodb/specifications/blob/master/source/server-discovery-and-monitoring/server-discovery-and-monitoring.md)).

</div>

# Class synopsis

<div data-wrapper="1" role="class">

MongoDB\Driver\Monitoring\ServerHeartbeatFailedEvent

</div>

<div data-wrapper="1" role="class">

final

</div>

<div data-wrapper="1" role="class">

MongoDB\Driver\Monitoring\ServerHeartbeatFailedEvent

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

string

</div>

<div data-wrapper="1" role="class">

host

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

port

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

awaited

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

duration

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

readonly

</div>

<div data-wrapper="1" role="class">

Exception

</div>

<div data-wrapper="1" role="class">

error

</div>

<div role="class" data-wrapper="1" role="comment">

Methods

</div>

# Properties

<div data-wrapper="1" role="class">

`host`  
The hostname of the server.

`port`  
The port of the server.

`awaited`  
Whether the heartbeat used a streaming protocol. The extension does not use the streaming protocol for monitoring, so this method will always return `false`.

`duration`  
The duration of the heartbeat in microseconds. The duration is a calculated value that includes the time to send the message and receive the response from the server.

`error`  
The exception that was thrown when the heartbeat failed.

</div>

# Changelog

| Version | Description |
|----|----|
| PECL mongodb 2.3.0 | Added public readonly properties. The `duration` property replaces the getDurationMicros method. |
