<!-- Source: PHP Documentation, php/doc-en, reference/spl/recursiveiteratoriterator.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

Can be used to iterate through recursive iterators.

</div>

<div data-wrapper="1" role="class">

Calls to methods that `RecursiveIteratorIterator` does not have are forwarded to the iterator at the current depth, as returned by RecursiveIteratorIterator::getSubIterator. This does not use [\_\_call()](#object.call).

</div>

# Class synopsis

<div data-wrapper="1" role="class">

RecursiveIteratorIterator

</div>

<div data-wrapper="1" role="class">

implements

</div>

<div data-wrapper="1" role="class">

OuterIterator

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

RecursiveIteratorIterator::LEAVES_ONLY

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

RecursiveIteratorIterator::SELF_FIRST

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

RecursiveIteratorIterator::CHILD_FIRST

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

RecursiveIteratorIterator::CATCH_GET_CHILD

</div>

<div role="class" data-wrapper="1" role="comment">

Methods

</div>

# Predefined Constants

<div data-wrapper="1" role="class">

`RecursiveIteratorIterator::LEAVES_ONLY`  

`RecursiveIteratorIterator::SELF_FIRST`  

`RecursiveIteratorIterator::CHILD_FIRST`  

`RecursiveIteratorIterator::CATCH_GET_CHILD`  

</div>

# Changelog

| Version | Description |
|---------|-------------|
