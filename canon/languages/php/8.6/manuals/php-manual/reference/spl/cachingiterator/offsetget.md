<!-- Source: PHP Documentation, php/doc-en, reference/spl/cachingiterator/offsetget.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

CachingIterator::offsetGet

Return an element from the cache

# Description

    mixed CachingIterator::offsetGet(string $key)

Returns the element stored under `key` in the cache. This method is called when the `CachingIterator` is read with [array syntax](#language.types.array.syntax.accessing), such as `$iterator['key']`.

The `CachingIterator::FULL_CACHE` flag must be set.

# Parameters

`key`  
The key of the element to retrieve.

# Return Values

Returns the cached element, or `null` if there is no element with the given `key` in the cache.

# Errors/Exceptions

Throws a BadMethodCallException if the `CachingIterator::FULL_CACHE` flag is not set.

Emits an `E_WARNING` if there is no element with the given `key` in the cache.

# Examples

<div class="example">

<div class="title">

Accessing elements that have been iterated over

</div>

```
<?php
$iterator = new CachingIterator(
    new ArrayIterator(['apple' => 3, 'banana' => 5, 'cherry' => 7]),
    CachingIterator::FULL_CACHE
);

foreach ($iterator as $fruit => $count) {
    if ($fruit === 'banana') {
        break;
    }
}

var_dump($iterator['apple']);
var_dump(isset($iterator['cherry']));
?>

   
```

    int(3)
    bool(false)

       

</div>

# See Also

CachingIterator::offsetExists

CachingIterator::offsetSet

CachingIterator::offsetUnset

CachingIterator::getCache
