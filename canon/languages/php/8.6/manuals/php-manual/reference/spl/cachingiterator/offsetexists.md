<!-- Source: PHP Documentation, php/doc-en, reference/spl/cachingiterator/offsetexists.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

CachingIterator::offsetExists

Check whether an element exists in the cache

# Description

    bool CachingIterator::offsetExists(string $key)

Checks whether an element is stored under `key` in the cache. This method is called when `isset` or `empty` is used on the `CachingIterator` with array syntax, such as `isset($iterator['key'])`.

The `CachingIterator::FULL_CACHE` flag must be set.

# Parameters

`key`  
The key being checked.

# Return Values

Returns `true` if an element is stored under `key` in the cache, `false` otherwise.

# Errors/Exceptions

Throws a BadMethodCallException if the `CachingIterator::FULL_CACHE` flag is not set.

# See Also

CachingIterator::offsetGet

CachingIterator::getCache
