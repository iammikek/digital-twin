<!-- Source: PHP Documentation, php/doc-en, reference/spl/cachingiterator/count.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

CachingIterator::count

Return the number of elements in the cache

# Description

    int CachingIterator::count()

Returns the number of elements in the cache. This is the number of elements iterated over so far, not the number of elements of the inner iterator. Elements are stored in the cache by key, so an element replaces any earlier element with the same key.

The `CachingIterator::FULL_CACHE` flag must be set.

# Parameters

# Return Values

Returns the number of elements in the cache.

# Errors/Exceptions

Throws a BadMethodCallException if the `CachingIterator::FULL_CACHE` flag is not set.

# Examples

<div class="example">

<div class="title">

CachingIterator::count example

</div>

```
<?php
$iterator = new CachingIterator(
    new ArrayIterator(['a', 'b', 'c']),
    CachingIterator::FULL_CACHE
);

foreach ($iterator as $value) {
    echo $value, ': ', count($iterator), "\n";
}
?>

   
```

    a: 1
    b: 2
    c: 3

       

</div>

# See Also

CachingIterator::getCache
