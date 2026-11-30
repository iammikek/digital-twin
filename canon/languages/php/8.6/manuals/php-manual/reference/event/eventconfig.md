<!-- Source: PHP Documentation, php/doc-en, reference/event/eventconfig.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

Represents configuration structure which could be used in construction of the `EventBase`.

</div>

# Class synopsis

<div data-wrapper="1" role="class">

EventConfig

</div>

<div data-wrapper="1" role="class">

final

</div>

<div data-wrapper="1" role="class">

EventConfig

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

EventConfig::FEATURE_ET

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

EventConfig::FEATURE_O1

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

EventConfig::FEATURE_FDS

</div>

<div data-wrapper="1" role="class">

4

</div>

<div role="class" data-wrapper="1" role="comment">

Methods

</div>

# Predefined Constants

<div data-wrapper="1" role="class">

`EventConfig::FEATURE_ET`  
Requires a backend method that supports edge-triggered I/O.

`EventConfig::FEATURE_O1`  
Requires a backend method where adding or deleting a single event, or having a single event become active, is an O(1) operation.

`EventConfig::FEATURE_FDS`  
Requires a backend method that can support arbitrary file descriptor types, and not just sockets.

</div>
