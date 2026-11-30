<!-- Source: PHP Documentation, php/doc-en, reference/spl/cachingiterator/next.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

CachingIterator::next

Move the iterator forward

# Description

    void CachingIterator::next()

Moves the iterator forward.

If the inner iterator is valid, its current key and element become the current key and element of the `CachingIterator`, and are added to the cache if `CachingIterator::FULL_CACHE` is set. The inner iterator is then moved forward. Otherwise, the `CachingIterator` is no longer valid.

# Parameters

# Return Values

# See Also

CachingIterator::rewind

CachingIterator::hasNext

CachingIterator::valid
