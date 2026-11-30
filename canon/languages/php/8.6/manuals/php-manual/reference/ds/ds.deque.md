<!-- Source: PHP Documentation, php/doc-en, reference/ds/ds.deque.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

A Deque (pronounced “deck”) is a sequence of values in a contiguous buffer that grows and shrinks automatically. The name is a common abbreviation of “double-ended queue” and is used internally by `Ds\Queue`.

</div>

<div data-wrapper="1" role="class">

Two pointers are used to keep track of a head and a tail. The pointers can “wrap around” the end of the buffer, which avoids the need to move other values around to make room. This makes shift and unshift very fast —  something a `Ds\Vector` can’t compete with.

</div>

<div data-wrapper="1" role="class">

Accessing a value by index requires a translation between the index and its corresponding position in the buffer: `((head + position) % capacity)`.

</div>

# Strengths

<div data-wrapper="1" role="class">

Supports array syntax (square brackets)., Uses less overall memory than an `array` for the same number of values., Automatically frees allocated memory when its size drops low enough., `get`, `set`, `push`, `pop`, `shift`, and `unshift` are all O(1).

</div>

# Weaknesses

<div data-wrapper="1" role="class">

Capacity must be a power of 2., `insert` and `remove` are O(n).

</div>

# Class synopsis

<div data-wrapper="1" role="class">

Ds\Deque

</div>

<div data-wrapper="1" role="class">

Ds\Deque

</div>

<div data-wrapper="1" role="class">

Ds\Sequence

</div>

<div data-wrapper="1" role="class">

ArrayAccess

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

Ds\Deque::MIN_CAPACITY

</div>

<div data-wrapper="1" role="class">

8

</div>

<div role="class" data-wrapper="1" role="comment">

Methods

</div>

# Predefined Constants

<div data-wrapper="1" role="class">

`Ds\Deque::MIN_CAPACITY`  

</div>

# Changelog

| Version       | Description                             |
|---------------|-----------------------------------------|
| PECL ds 1.3.0 | The class now implements `ArrayAccess`. |
