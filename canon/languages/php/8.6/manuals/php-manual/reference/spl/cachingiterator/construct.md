<!-- Source: PHP Documentation, php/doc-en, reference/spl/cachingiterator/construct.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

CachingIterator::\_\_construct

Construct a new CachingIterator object for the iterator

# Description

<div data-wrapper="1" role="CachingIterator">

public

</div>

<div data-wrapper="1" role="CachingIterator">

CachingIterator::\_\_construct

</div>

<div data-wrapper="1" role="CachingIterator">

Iterator

</div>

<div data-wrapper="1" role="CachingIterator">

iterator

</div>

<div data-wrapper="1" role="CachingIterator">

int

</div>

<div data-wrapper="1" role="CachingIterator">

flags

</div>

<div data-wrapper="1" role="CachingIterator">

CachingIterator::CALL_TOSTRING

</div>

Creates a `CachingIterator` that iterates over `iterator`, staying one element ahead of it.

# Parameters

`iterator`  
The iterator to cache.

`flags`  
A bitmask of the [CachingIterator constants](#cachingiterator.constants).

At most one of `CachingIterator::CALL_TOSTRING`, `CachingIterator::TOSTRING_USE_KEY`, `CachingIterator::TOSTRING_USE_CURRENT` and `CachingIterator::TOSTRING_USE_INNER` may be given. It selects what CachingIterator::\_\_toString returns; if none of them is given, calling it throws an exception.

`CachingIterator::FULL_CACHE` keeps every element that has been iterated over, so that it can be accessed with [array syntax](#language.types.array.syntax.accessing) or retrieved with CachingIterator::getCache.

# Errors/Exceptions

Throws a ValueError if `flags` contains more than one of `CachingIterator::CALL_TOSTRING`, `CachingIterator::TOSTRING_USE_KEY`, `CachingIterator::TOSTRING_USE_CURRENT` and `CachingIterator::TOSTRING_USE_INNER`.

# Changelog

| Version | Description |
|----|----|
| 8.0.0 | Now throws a ValueError if `flags` contains more than one of the string conversion flags; previously, an InvalidArgumentException was thrown. |

# Notes

> [!CAUTION]
> With `CachingIterator::CALL_TOSTRING`, which is the default, each element is converted to a `string` as soon as the iterator moves to it, whether or not CachingIterator::\_\_toString is ever called. An element that is an `array` raises an `E_WARNING`, and an object that does not implement [\_\_toString()](#object.tostring) throws an Error. To iterate over such elements, pass `flags` that do not contain `CachingIterator::CALL_TOSTRING`, such as `0`.

# See Also

CachingIterator::setFlags

CachingIterator::\_\_toString

RecursiveCachingIterator::\_\_construct
