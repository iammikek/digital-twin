<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/mongodb/driver/writeconcern.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

`MongoDB\Driver\WriteConcern` describes the level of acknowledgement requested from MongoDB for write operations to a standalone `mongod` or to replica sets or to sharded clusters. In sharded clusters, `mongos` instances will pass the write concern on to the shards.

</div>

# Class synopsis

<div data-wrapper="1" role="class">

MongoDB\Driver\WriteConcern

</div>

<div data-wrapper="1" role="class">

final

</div>

<div data-wrapper="1" role="class">

MongoDB\Driver\WriteConcern

</div>

<div data-wrapper="1" role="class">

MongoDB\BSON\Serializable

</div>

<div data-wrapper="1" role="class">

Serializable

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

MongoDB\Driver\WriteConcern::MAJORITY

</div>

<div data-wrapper="1" role="class">

"majority"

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

int

</div>

<div data-wrapper="1" role="class">

null

</div>

<div data-wrapper="1" role="class">

w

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

null

</div>

<div data-wrapper="1" role="class">

j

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

wtimeout

</div>

<div role="class" data-wrapper="1" role="comment">

Methods

</div>

# Properties

<div data-wrapper="1" role="class">

`w`  
The write concern value (integer number of nodes, the string `"majority"`, or a custom write concern tag name), or `null` if not set.

`j`  
Whether write operations must be committed to the journal before acknowledged, or `null` if not specified.

`wtimeout`  
The timeout in milliseconds to wait for write concern acknowledgement. A value of `0` means to wait indefinitely.

</div>

# Predefined Constants

<div data-wrapper="1" role="class">

`MongoDB\Driver\WriteConcern::MAJORITY`  
Majority of all the members in the set; arbiters, non-voting members, passive members, hidden members and delayed members are all included in the definition of majority write concern.

</div>

# Changelog

| Version            | Description                           |
|--------------------|---------------------------------------|
| PECL mongodb 2.3.0 | Added public readonly properties.     |
| PECL mongodb 1.7.0 | Implements Serializable.              |
| PECL mongodb 1.2.0 | Implements MongoDB\BSON\Serializable. |
