<!-- Source: PHP Documentation, php/doc-en, reference/spl/cachingiterator.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

This object supports cached iteration over another iterator.

</div>

<div data-wrapper="1" role="class">

A `CachingIterator` is always one element ahead of its inner iterator: when it moves to an element, it stores the key and value of that element, and then moves the inner iterator forward. This makes it possible to know whether the current element is the last one, with CachingIterator::hasNext.

</div>

<div data-wrapper="1" role="class">

With the `CachingIterator::FULL_CACHE` flag, it also keeps every element that has been iterated over, which can then be accessed with array syntax or retrieved with CachingIterator::getCache.

</div>

# Class synopsis

<div data-wrapper="1" role="class">

CachingIterator

</div>

<div data-wrapper="1" role="class">

extends

</div>

<div data-wrapper="1" role="class">

IteratorIterator

</div>

<div data-wrapper="1" role="class">

implements

</div>

<div data-wrapper="1" role="class">

ArrayAccess

</div>

<div data-wrapper="1" role="class">

Countable

</div>

<div data-wrapper="1" role="class">

Stringable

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

CachingIterator::CALL_TOSTRING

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

CachingIterator::CATCH_GET_CHILD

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

CachingIterator::TOSTRING_USE_KEY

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

CachingIterator::TOSTRING_USE_CURRENT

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

CachingIterator::TOSTRING_USE_INNER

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

CachingIterator::FULL_CACHE

</div>

<div role="class" data-wrapper="1" role="comment">

Methods

</div>

<div role="class" data-wrapper="1" role="comment">

Inherited methods

</div>

# Predefined Constants

<div data-wrapper="1" role="class">

`CachingIterator::CALL_TOSTRING`  
Convert every element to string.

`CachingIterator::CATCH_GET_CHILD`  
Don't throw exception in accessing children.

`CachingIterator::TOSTRING_USE_KEY`  
Use [key](#cachingiterator.key) for conversion to string.

`CachingIterator::TOSTRING_USE_CURRENT`  
Use [current](#cachingiterator.current) for conversion to string.

`CachingIterator::TOSTRING_USE_INNER`  
Use [inner](#iteratoriterator.getinneriterator) for conversion to string.

`CachingIterator::FULL_CACHE`  
Cache all read data.

</div>

# Changelog

| Version | Description                                  |
|---------|----------------------------------------------|
| 8.0.0   | `CachingIterator` implements Stringable now. |

# Changelog

| Version | Description |
|---------|-------------|
