<!-- Source: PHP Documentation, php/doc-en, reference/spl/cachingiterator/offsetset.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

CachingIterator::offsetSet

Set an element in the cache

# Description

    void CachingIterator::offsetSet(string $key, mixed $value)

Stores `value` under `key` in the cache. This method is called when a value is assigned to the `CachingIterator` with array syntax, such as `$iterator['key'] = $value`. The inner iterator is not modified.

The `CachingIterator::FULL_CACHE` flag must be set.

# Parameters

`key`  
The key of the element to be set.

`value`  
The new value for the `key`.

# Return Values

# Errors/Exceptions

Throws a BadMethodCallException if the `CachingIterator::FULL_CACHE` flag is not set.

# See Also

CachingIterator::offsetGet

CachingIterator::offsetUnset

CachingIterator::getCache
