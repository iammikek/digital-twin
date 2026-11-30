<!-- Source: PHP Documentation, php/doc-en, reference/spl/cachingiterator/valid.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

CachingIterator::valid

Check whether the current element is valid

# Description

    bool CachingIterator::valid()

Checks whether the current element is valid.

A `CachingIterator` has no current element until CachingIterator::rewind is called, which [`foreach`](#control-structures.foreach) does automatically.

# Parameters

# Return Values

Returns `true` if the current element is valid, `false` otherwise.

# See Also

CachingIterator::hasNext

CachingIterator::rewind
