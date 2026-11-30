<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/mongodb/driver/monitoring/topologyopeningevent.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

The `MongoDB\Driver\Monitoring\TopologyOpeningEvent` class encapsulates information about an opened topology.

</div>

> [!NOTE]
> Due to the driver's [connection handling and persistence](#mongodb.connection-handling) behavior, this event may not be observed if a `MongoDB\Driver\Manager` uses a previously persisted [libmongoc](https://github.com/mongodb/mongo-c-driver) client.

# Class synopsis

<div data-wrapper="1" role="class">

MongoDB\Driver\Monitoring\TopologyOpeningEvent

</div>

<div data-wrapper="1" role="class">

final

</div>

<div data-wrapper="1" role="class">

MongoDB\Driver\Monitoring\TopologyOpeningEvent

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
