<!-- Source: PHP Documentation, php/doc-en, reference/spl/multipleiterator.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

An Iterator that iterates over all attached iterators in parallel. At each step, it yields an `array` containing the current element of each attached iterator, and moves all of them forward together.

</div>

# Class synopsis

<div data-wrapper="1" role="class">

MultipleIterator

</div>

<div data-wrapper="1" role="class">

implements

</div>

<div data-wrapper="1" role="class">

Iterator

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

MultipleIterator::MIT_NEED_ANY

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

MultipleIterator::MIT_NEED_ALL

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

MultipleIterator::MIT_KEYS_NUMERIC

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

MultipleIterator::MIT_KEYS_ASSOC

</div>

<div role="class" data-wrapper="1" role="comment">

Methods

</div>

# Predefined Constants

<div data-wrapper="1" role="class">

`MultipleIterator::MIT_NEED_ANY`  
Do not require all sub iterators to be valid in iteration.

`MultipleIterator::MIT_NEED_ALL`  
Require all sub iterators to be valid in iteration.

`MultipleIterator::MIT_KEYS_NUMERIC`  
Keys are created from the sub iterators position.

`MultipleIterator::MIT_KEYS_ASSOC`  
Keys are created from sub iterators associated information.

</div>

# Changelog

| Version | Description |
|---------|-------------|
