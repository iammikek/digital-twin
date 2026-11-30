<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/mongodb/driver/server.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

# Class synopsis

<div data-wrapper="1" role="class">

MongoDB\Driver\Server

</div>

<div data-wrapper="1" role="class">

final

</div>

<div data-wrapper="1" role="class">

MongoDB\Driver\Server

</div>

<div role="class" data-wrapper="1" role="comment">

Constants

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

MongoDB\Driver\Server::TYPE_UNKNOWN

</div>

<div data-wrapper="1" role="class">

0

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

MongoDB\Driver\Server::TYPE_STANDALONE

</div>

<div data-wrapper="1" role="class">

1

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

MongoDB\Driver\Server::TYPE_MONGOS

</div>

<div data-wrapper="1" role="class">

2

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

MongoDB\Driver\Server::TYPE_POSSIBLE_PRIMARY

</div>

<div data-wrapper="1" role="class">

3

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

MongoDB\Driver\Server::TYPE_RS_PRIMARY

</div>

<div data-wrapper="1" role="class">

4

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

MongoDB\Driver\Server::TYPE_RS_SECONDARY

</div>

<div data-wrapper="1" role="class">

5

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

MongoDB\Driver\Server::TYPE_RS_ARBITER

</div>

<div data-wrapper="1" role="class">

6

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

MongoDB\Driver\Server::TYPE_RS_OTHER

</div>

<div data-wrapper="1" role="class">

7

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

MongoDB\Driver\Server::TYPE_RS_GHOST

</div>

<div data-wrapper="1" role="class">

8

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

MongoDB\Driver\Server::TYPE_LOAD_BALANCER

</div>

<div data-wrapper="1" role="class">

9

</div>

<div role="class" data-wrapper="1" role="comment">

Methods

</div>

# Predefined Constants

<div data-wrapper="1" role="class">

`MongoDB\Driver\Server::TYPE_UNKNOWN`  
Unknown server type, returned by MongoDB\Driver\Server::getType.

`MongoDB\Driver\Server::TYPE_STANDALONE`  
Standalone server type, returned by MongoDB\Driver\Server::getType.

`MongoDB\Driver\Server::TYPE_MONGOS`  
Mongos server type, returned by MongoDB\Driver\Server::getType.

`MongoDB\Driver\Server::TYPE_POSSIBLE_PRIMARY`  
Replica set possible primary server type, returned by MongoDB\Driver\Server::getType.

A server may be identified as a possible primary if it has not yet been checked but another member of the replica set thinks it is the primary.

`MongoDB\Driver\Server::TYPE_RS_PRIMARY`  
Replica set primary server type, returned by MongoDB\Driver\Server::getType.

`MongoDB\Driver\Server::TYPE_RS_SECONDARY`  
Replica set secondary server type, returned by MongoDB\Driver\Server::getType.

`MongoDB\Driver\Server::TYPE_RS_ARBITER`  
Replica set arbiter server type, returned by MongoDB\Driver\Server::getType.

`MongoDB\Driver\Server::TYPE_RS_OTHER`  
Replica set other server type, returned by MongoDB\Driver\Server::getType.

Such servers may be hidden, starting up, or recovering. They cannot be queried, but their hosts lists are useful for discovering the current replica set configuration.

`MongoDB\Driver\Server::TYPE_RS_GHOST`  
Replica set ghost server type, returned by MongoDB\Driver\Server::getType.

Servers may be identified as such in at least three situations: briefly during server startup; in an uninitialized replica set; or when the server is shunned (i.e. removed from the replica set config). They cannot be queried, nor can their host list be used to discover the current replica set configuration; however, the client may monitor this server in hope that it transitions to a more useful state.

`MongoDB\Driver\Server::TYPE_LOAD_BALANCER`  
Load balancer server type, returned by MongoDB\Driver\Server::getType.

</div>

# Changelog

| Version | Description |
|----|----|
| PECL mongodb 1.11.0 | Added the `MongoDB\Driver\Server::TYPE_LOAD_BALANCER` constant. |
