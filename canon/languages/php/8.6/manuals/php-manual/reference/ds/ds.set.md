<!-- Source: PHP Documentation, php/doc-en, reference/ds/ds.set.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

A Set is a sequence of unique values. This implementation uses the same hash table as `Ds\Map`, where values are used as keys and the mapped value is ignored.

</div>

# Strengths

<div data-wrapper="1" role="class">

Values can be any type, including objects., Supports array syntax (square brackets)., Insertion order is preserved., Automatically frees allocated memory when its size drops low enough., `add`, `remove` and `contains` are all O(1).

</div>

# Weaknesses

<div data-wrapper="1" role="class">

Doesn’t support `push`, `pop`, `insert`, `shift`, or `unshift`., `get` is O(n) if there are deleted values in the buffer before the accessed index, O(1) otherwise.

</div>

# Class synopsis

<div data-wrapper="1" role="class">

Ds\Set

</div>

<div data-wrapper="1" role="class">

Ds\Set

</div>

<div data-wrapper="1" role="class">

Ds\Collection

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

Ds\Set::MIN_CAPACITY

</div>

<div data-wrapper="1" role="class">

8

</div>

<div role="class" data-wrapper="1" role="comment">

Methods

</div>

# Predefined Constants

<div data-wrapper="1" role="class">

`Ds\Set::MIN_CAPACITY`  

</div>

# Changelog

| Version       | Description                                  |
|---------------|----------------------------------------------|
| PECL ds 1.3.0 | The class now implements `ArrayAccess`.      |
| PECL ds 1.2.7 | Added the Ds\Set::map method.                |
| PECL ds 1.2.0 | `Ds\Set::MIN_CAPACITY` changed from 16 to 8. |
