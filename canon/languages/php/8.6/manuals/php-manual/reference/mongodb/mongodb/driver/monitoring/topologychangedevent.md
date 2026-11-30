<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/mongodb/driver/monitoring/topologychangedevent.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

The `MongoDB\Driver\Monitoring\TopologyChangedEvent` class encapsulates information about a changed topology description. For example, a topology discovering a new replica set primary would cause its topology description to change.

</div>

# Class synopsis

<div data-wrapper="1" role="class">

MongoDB\Driver\Monitoring\TopologyChangedEvent

</div>

<div data-wrapper="1" role="class">

final

</div>

<div data-wrapper="1" role="class">

MongoDB\Driver\Monitoring\TopologyChangedEvent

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

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

readonly

</div>

<div data-wrapper="1" role="class">

MongoDB\Driver\TopologyDescription

</div>

<div data-wrapper="1" role="class">

newDescription

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

readonly

</div>

<div data-wrapper="1" role="class">

MongoDB\Driver\TopologyDescription

</div>

<div data-wrapper="1" role="class">

previousDescription

</div>

<div role="class" data-wrapper="1" role="comment">

Methods

</div>

# Properties

<div data-wrapper="1" role="class">

`topologyId`  
The topology ID.

`newDescription`  
The new topology description.

`previousDescription`  
The previous topology description.

</div>

# Changelog

| Version            | Description                       |
|--------------------|-----------------------------------|
| PECL mongodb 2.3.0 | Added public readonly properties. |
