<!-- Source: PHP Documentation, php/doc-en, reference/spl/cachingiterator/key.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

CachingIterator::key

Return the key for the current element

# Description

    mixed CachingIterator::key()

Returns the key of the current element.

As the `CachingIterator` is one element ahead of its inner iterator, this is the key that was stored when the iterator last moved, not the current key of the inner iterator.

# Parameters

# Return Values

Returns the key of the current element, or `null` if the iterator is not [valid](#cachingiterator.valid).

# See Also

CachingIterator::current

CachingIterator::valid

Iterator::key
