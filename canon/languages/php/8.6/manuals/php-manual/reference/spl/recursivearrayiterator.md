<!-- Source: PHP Documentation, php/doc-en, reference/spl/recursivearrayiterator.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

This iterator allows for unsetting and modifying values and keys while iterating over arrays and objects, in the same way as the `ArrayIterator`. Additionally, it is possible to iterate over the current iterator entry.

</div>

# Class synopsis

<div data-wrapper="1" role="class">

RecursiveArrayIterator

</div>

<div data-wrapper="1" role="class">

extends

</div>

<div data-wrapper="1" role="class">

ArrayIterator

</div>

<div data-wrapper="1" role="class">

implements

</div>

<div data-wrapper="1" role="class">

RecursiveIterator

</div>

<div role="class" data-wrapper="1" role="comment">

Inherited constants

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

RecursiveArrayIterator::CHILD_ARRAYS_ONLY

</div>

<div role="class" data-wrapper="1" role="comment">

Methods

</div>

<div role="class" data-wrapper="1" role="comment">

Inherited methods

</div>

# Predefined Constants

## RecursiveArrayIterator Flags

<div data-wrapper="1" role="class">

`RecursiveArrayIterator::CHILD_ARRAYS_ONLY`  
Treat only arrays (not objects) as having children for recursive iteration.

</div>

# Changelog

| Version | Description |
|---------|-------------|
