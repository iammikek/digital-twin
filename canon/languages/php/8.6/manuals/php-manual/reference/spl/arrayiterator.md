<!-- Source: PHP Documentation, php/doc-en, reference/spl/arrayiterator.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

Allows the removal of elements, and the modification of keys or values while iterating over `array`s or `object`s.

</div>

<div data-wrapper="1" role="class">

To iterate the same array more than once, it is recommended to instantiate `ArrayObject` and use the `ArrayIterator` instance either implicitly created when using [`foreach`](#control-structures.foreach) to iterate over the array stored internally, or create one by calling the ArrayObject::getIterator method manually.

</div>

# Class synopsis

<div data-wrapper="1" role="class">

ArrayIterator

</div>

<div data-wrapper="1" role="class">

implements

</div>

<div data-wrapper="1" role="class">

SeekableIterator

</div>

<div data-wrapper="1" role="class">

ArrayAccess

</div>

<div data-wrapper="1" role="class">

Serializable

</div>

<div data-wrapper="1" role="class">

Countable

</div>

<div role="class" data-wrapper="1" role="comment">

Constants

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

ArrayIterator::STD_PROP_LIST

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

ArrayIterator::ARRAY_AS_PROPS

</div>

<div role="class" data-wrapper="1" role="comment">

Methods

</div>

# Predefined Constants

## ArrayIterator Flags

<div data-wrapper="1" role="class">

`ArrayIterator::STD_PROP_LIST`  
Properties of the object have their normal functionality when accessed as list (`var_dump`, [`foreach`](#control-structures.foreach), etc.).

`ArrayIterator::ARRAY_AS_PROPS`  
Entries can be accessed as properties (read and write).

</div>

# Changelog

| Version | Description |
|---------|-------------|
