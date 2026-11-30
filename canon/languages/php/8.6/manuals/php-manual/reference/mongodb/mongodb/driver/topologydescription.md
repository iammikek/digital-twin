<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/mongodb/driver/topologydescription.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

The `MongoDB\Driver\TopologyDescription` class is a value object that represents a topology to which the driver is connected. Instances of this class are returned by `MongoDB\Driver\Monitoring\TopologyChangedEvent` methods.

</div>

# Class synopsis

<div data-wrapper="1" role="class">

MongoDB\Driver\TopologyDescription

</div>

<div data-wrapper="1" role="class">

final

</div>

<div data-wrapper="1" role="class">

MongoDB\Driver\TopologyDescription

</div>

<div role="class" data-wrapper="1" role="comment">

Constants

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

string

</div>

<div data-wrapper="1" role="class">

MongoDB\Driver\TopologyDescription::TYPE_UNKNOWN

</div>

<div data-wrapper="1" role="class">

"Unknown"

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

string

</div>

<div data-wrapper="1" role="class">

MongoDB\Driver\TopologyDescription::TYPE_SINGLE

</div>

<div data-wrapper="1" role="class">

"Single"

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

string

</div>

<div data-wrapper="1" role="class">

MongoDB\Driver\TopologyDescription::TYPE_SHARDED

</div>

<div data-wrapper="1" role="class">

"Sharded"

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

string

</div>

<div data-wrapper="1" role="class">

MongoDB\Driver\TopologyDescription::TYPE_REPLICA_SET_NO_PRIMARY

</div>

<div data-wrapper="1" role="class">

"ReplicaSetNoPrimary"

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

string

</div>

<div data-wrapper="1" role="class">

MongoDB\Driver\TopologyDescription::TYPE_REPLICA_SET_WITH_PRIMARY

</div>

<div data-wrapper="1" role="class">

"ReplicaSetWithPrimary"

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

string

</div>

<div data-wrapper="1" role="class">

MongoDB\Driver\TopologyDescription::TYPE_LOAD_BALANCED

</div>

<div data-wrapper="1" role="class">

"LoadBalanced"

</div>

<div role="class" data-wrapper="1" role="comment">

Methods

</div>

# Predefined Constants

<div data-wrapper="1" role="class">

`MongoDB\Driver\TopologyDescription::TYPE_UNKNOWN`  
Unknown topology type, returned by MongoDB\Driver\TopologyDescription::getType.

`MongoDB\Driver\TopologyDescription::TYPE_SINGLE`  
Single server (i.e. direct connection), returned by MongoDB\Driver\TopologyDescription::getType.

`MongoDB\Driver\TopologyDescription::TYPE_SHARDED`  
Sharded cluster, returned by MongoDB\Driver\TopologyDescription::getType.

`MongoDB\Driver\TopologyDescription::TYPE_REPLICA_SET_NO_PRIMARY`  
Replica set with no primary server, returned by MongoDB\Driver\TopologyDescription::getType.

`MongoDB\Driver\TopologyDescription::TYPE_REPLICA_SET_WITH_PRIMARY`  
Replica set with a primary server, returned by MongoDB\Driver\TopologyDescription::getType.

`MongoDB\Driver\TopologyDescription::TYPE_LOAD_BALANCED`  
Load balanced topology, returned by MongoDB\Driver\TopologyDescription::getType.

</div>
