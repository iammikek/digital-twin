<!-- Source: PHP Documentation, php/doc-en, reference/ds/ds.vector.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

A Vector is a sequence of values in a contiguous buffer that grows and shrinks automatically. It’s the most efficient sequential structure because a value’s index is a direct mapping to its index in the buffer, and the growth factor isn't bound to a specific multiple or exponent.

</div>

# Strengths

<div data-wrapper="1" role="class">

Supports array syntax (square brackets)., Uses less overall memory than an `array` for the same number of values., Automatically frees allocated memory when its size drops low enough., Capacity does not have to be a power of 2., `get`, `set`, `push`, `pop` are all O(1).

</div>

# Weaknesses

<div data-wrapper="1" role="class">

`shift`, `unshift`, `insert` and `remove` are all O(n).

</div>

# Class synopsis

<div data-wrapper="1" role="class">

Ds\Vector

</div>

<div data-wrapper="1" role="class">

Ds\Vector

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

Ds\Vector::MIN_CAPACITY

</div>

<div data-wrapper="1" role="class">

8

</div>

<div role="class" data-wrapper="1" role="comment">

Methods

</div>

# Predefined Constants

<div data-wrapper="1" role="class">

`Ds\Vector::MIN_CAPACITY`  

</div>

# Changelog

| Version       | Description                                     |
|---------------|-------------------------------------------------|
| PECL ds 1.3.0 | The class now implements `ArrayAccess`.         |
| PECL ds 1.2.0 | `Ds\Vector::MIN_CAPACITY` changed from 10 to 8. |
