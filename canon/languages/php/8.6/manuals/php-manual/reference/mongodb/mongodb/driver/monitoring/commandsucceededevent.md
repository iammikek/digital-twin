<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/mongodb/driver/monitoring/commandsucceededevent.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

The `MongoDB\Driver\Monitoring\CommandSucceededEvent` class encapsulates information about a successful command.

</div>

# Class synopsis

<div data-wrapper="1" role="class">

MongoDB\Driver\Monitoring\CommandSucceededEvent

</div>

<div data-wrapper="1" role="class">

final

</div>

<div data-wrapper="1" role="class">

MongoDB\Driver\Monitoring\CommandSucceededEvent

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

string

</div>

<div data-wrapper="1" role="class">

commandName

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

databaseName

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

object

</div>

<div data-wrapper="1" role="class">

reply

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

operationId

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

requestId

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

readonly

</div>

<div data-wrapper="1" role="class">

MongoDB\BSON\ObjectId

</div>

<div data-wrapper="1" role="class">

null

</div>

<div data-wrapper="1" role="class">

serviceId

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

null

</div>

<div data-wrapper="1" role="class">

serverConnectionId

</div>

<div role="class" data-wrapper="1" role="comment">

Methods

</div>

# Properties

<div data-wrapper="1" role="class">

`host`  
The hostname of the server that executed the command.

`port`  
The port of the server that executed the command.

`commandName`  
The command name.

`databaseName`  
The database name.

`duration`  
The duration of the command in microseconds. The duration is a calculated value that includes the time to send the message and receive the response from the server.

`reply`  
The reply document returned by the server.

`operationId`  
The operation ID. This may be used to link events together such as bulk writes, which may dispatch multiple commands.

`requestId`  
The request ID. This may be used to associate this `MongoDB\Driver\Monitoring\CommandSucceededEvent` with a corresponding `MongoDB\Driver\Monitoring\CommandStartedEvent`.

`serviceId`  
The service ID, or `null` if the server does not support it (i.e. not using load-balanced mode).

`serverConnectionId`  
The server connection ID, or `null` if not available.

</div>

# Changelog

| Version | Description |
|----|----|
| PECL mongodb 2.3.0 | Added public readonly properties. The `duration` property replaces the getDurationMicros method. |
