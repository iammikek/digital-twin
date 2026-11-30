<!-- Source: PHP Documentation, php/doc-en, reference/spl/recursivecachingiterator/construct.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

RecursiveCachingIterator::\_\_construct

Construct

# Description

<div data-wrapper="1" role="RecursiveCachingIterator">

public

</div>

<div data-wrapper="1" role="RecursiveCachingIterator">

RecursiveCachingIterator::\_\_construct

</div>

<div data-wrapper="1" role="RecursiveCachingIterator">

Iterator

</div>

<div data-wrapper="1" role="RecursiveCachingIterator">

iterator

</div>

<div data-wrapper="1" role="RecursiveCachingIterator">

int

</div>

<div data-wrapper="1" role="RecursiveCachingIterator">

flags

</div>

<div data-wrapper="1" role="RecursiveCachingIterator">

RecursiveCachingIterator::CALL_TOSTRING

</div>

Constructs a new `RecursiveCachingIterator`, which consists of a passed in `iterator`.

Whether the current element has children is checked when the iterator moves to it. If it does, its children are wrapped in a new `RecursiveCachingIterator` created with the same `flags`, which RecursiveCachingIterator::getChildren returns.

# Parameters

`iterator`  
The iterator being used. It must be a RecursiveIterator.

`flags`  
A bitmask of the [CachingIterator constants](#cachingiterator.constants), as for CachingIterator::\_\_construct.

With `CachingIterator::CATCH_GET_CHILD`, an exception thrown by the RecursiveIterator::hasChildren or RecursiveIterator::getChildren method of the inner iterator is discarded, and the current element is treated as having no children.

# Errors/Exceptions

Throws a TypeError if `iterator` is not a RecursiveIterator.

Throws a ValueError if `flags` contains more than one of `CachingIterator::CALL_TOSTRING`, `CachingIterator::TOSTRING_USE_KEY`, `CachingIterator::TOSTRING_USE_CURRENT` and `CachingIterator::TOSTRING_USE_INNER`.

# Changelog

| Version | Description |
|----|----|
| 8.0.0 | Now throws a ValueError if `flags` contains more than one of the string conversion flags; previously, an InvalidArgumentException was thrown. |

# See Also

CachingIterator::\_\_construct
