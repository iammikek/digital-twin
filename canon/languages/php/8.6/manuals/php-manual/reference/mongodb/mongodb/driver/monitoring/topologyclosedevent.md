<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/mongodb/driver/monitoring/topologyclosedevent.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

The `MongoDB\Driver\Monitoring\TopologyClosedEvent` class encapsulates information about a closed topology.

</div>

> [!NOTE]
> Due to the driver's [connection handling and persistence](#mongodb.connection-handling) behavior, this event can only be observed when a `MongoDB\Driver\Manager` is created with the `"disableClientPersistence"` driver option and freed before request shutdown (RSHUTDOWN).

# Class synopsis

<div data-wrapper="1" role="class">

MongoDB\Driver\Monitoring\TopologyClosedEvent

</div>

<div data-wrapper="1" role="class">

final

</div>

<div data-wrapper="1" role="class">

MongoDB\Driver\Monitoring\TopologyClosedEvent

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

MongoDB\BSON\ObjectId

</div>

<div data-wrapper="1" role="class">

topologyId

</div>

<div role="class" data-wrapper="1" role="comment">

Methods

</div>

# Properties

<div data-wrapper="1" role="class">

`topologyId`  
The topology ID.

</div>

# Changelog

| Version            | Description                       |
|--------------------|-----------------------------------|
| PECL mongodb 2.3.0 | Added public readonly properties. |
