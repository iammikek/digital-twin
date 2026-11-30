<!-- Source: PHP Documentation, php/doc-en, reference/spl/arrayobject.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

This class allows objects to work as arrays.

</div>

> [!NOTE]
> Wrapping objects with this class is fundamentally flawed, and therefore its usage with objects is discouraged.

# Class synopsis

<div data-wrapper="1" role="class">

ArrayObject

</div>

<div data-wrapper="1" role="class">

implements

</div>

<div data-wrapper="1" role="class">

IteratorAggregate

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

ArrayObject::STD_PROP_LIST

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

ArrayObject::ARRAY_AS_PROPS

</div>

<div role="class" data-wrapper="1" role="comment">

Methods

</div>

# Predefined Constants

## ArrayObject Flags

<div data-wrapper="1" role="class">

`ArrayObject::STD_PROP_LIST`  
Properties of the object have their normal functionality when accessed as list (`var_dump`, [`foreach`](#control-structures.foreach), etc.).

`ArrayObject::ARRAY_AS_PROPS`  
Entries can be accessed as properties (read and write). The `ArrayObject` class uses its own logic to access properties, thus no warning or error is raised when trying to read or write dynamic properties.

</div>

# Changelog

| Version | Description |
|---------|-------------|
