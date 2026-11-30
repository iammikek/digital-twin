<!-- Source: PHP Documentation, php/doc-en, reference/spl/cachingiterator/offsetunset.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

CachingIterator::offsetUnset

Remove an element from the cache

# Description

    void CachingIterator::offsetUnset(string $key)

Removes the element stored under `key` from the cache. This method is called when `unset` is used on the `CachingIterator` with array syntax, such as `unset($iterator['key'])`. The inner iterator is not modified.

The `CachingIterator::FULL_CACHE` flag must be set.

# Parameters

`key`  
The key of the element to be removed.

# Return Values

# Errors/Exceptions

Throws a BadMethodCallException if the `CachingIterator::FULL_CACHE` flag is not set.

# See Also

CachingIterator::offsetExists

CachingIterator::offsetSet

CachingIterator::getCache
