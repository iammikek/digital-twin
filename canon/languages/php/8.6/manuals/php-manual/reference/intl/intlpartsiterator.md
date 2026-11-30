<!-- Source: PHP Documentation, php/doc-en, reference/intl/intlpartsiterator.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

Objects of this class can be obtained from `IntlBreakIterator` objects. While the break iterators provide a sequence of boundary positions when iterated, `IntlPartsIterator` objects provide, as a convenience, the text fragments comprehended between two successive boundaries.

</div>

<div data-wrapper="1" role="class">

The keys may represent the offset of the left boundary, right boundary, or they may just the sequence of non-negative integers. See `IntlBreakIterator::getPartsIterator`.

</div>

# Class synopsis

<div data-wrapper="1" role="class">

IntlPartsIterator

</div>

<div data-wrapper="1" role="class">

extends

</div>

<div data-wrapper="1" role="class">

IntlIterator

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

IntlPartsIterator::KEY_SEQUENTIAL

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

IntlPartsIterator::KEY_LEFT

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

IntlPartsIterator::KEY_RIGHT

</div>

<div role="class" data-wrapper="1" role="comment">

Methods

</div>

<div role="class" data-wrapper="1" role="comment">

Inherited methods

</div>

# Predefined Constants

<div data-wrapper="1" role="class">

`IntlPartsIterator::KEY_SEQUENTIAL` `int`  

`IntlPartsIterator::KEY_LEFT` `int`  

`IntlPartsIterator::KEY_RIGHT` `int`  

</div>

# Changelog

| Version | Description                        |
|---------|------------------------------------|
| 8.4.0   | The class constants are now typed. |
