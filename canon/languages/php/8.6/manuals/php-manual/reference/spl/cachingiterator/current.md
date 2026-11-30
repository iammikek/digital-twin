<!-- Source: PHP Documentation, php/doc-en, reference/spl/cachingiterator/current.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

CachingIterator::current

Return the current element

# Description

    mixed CachingIterator::current()

Returns the current element.

As the `CachingIterator` is one element ahead of its inner iterator, this is the element that was stored when the iterator last moved, not the current element of the inner iterator.

# Parameters

# Return Values

Returns the current element, or `null` if the iterator is not [valid](#cachingiterator.valid).

# See Also

CachingIterator::key

CachingIterator::valid

Iterator::current
