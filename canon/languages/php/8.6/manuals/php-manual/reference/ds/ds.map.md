<!-- Source: PHP Documentation, php/doc-en, reference/ds/ds.map.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

A Map is a sequential collection of key-value pairs, almost identical to an `array` used in a similar context. Keys can be any type, but must be unique. Values are replaced if added to the map using the same key.

</div>

# Strengths

<div data-wrapper="1" role="class">

Keys and values can be any type, including objects., Supports array syntax (square brackets)., Insertion order is preserved., Performance and memory efficiency is very similar to an `array`., Automatically frees allocated memory when its size drops low enough.

</div>

# Weaknesses

<div data-wrapper="1" role="class">

Can’t be converted to an array when objects are used as keys.

</div>

# Class synopsis

<div data-wrapper="1" role="class">

Ds\Map

</div>

<div data-wrapper="1" role="class">

Ds\Map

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

Ds\Map::MIN_CAPACITY

</div>

<div data-wrapper="1" role="class">

8

</div>

<div role="class" data-wrapper="1" role="comment">

Methods

</div>

# Predefined Constants

<div data-wrapper="1" role="class">

`Ds\Map::MIN_CAPACITY`  

</div>

# Changelog

| Version       | Description                                  |
|---------------|----------------------------------------------|
| PECL ds 1.3.0 | The class now implements `ArrayAccess`.      |
| PECL ds 1.2.0 | `Ds\Map::MIN_CAPACITY` changed from 16 to 8. |
