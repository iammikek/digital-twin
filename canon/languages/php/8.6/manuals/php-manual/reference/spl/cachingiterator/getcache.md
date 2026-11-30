<!-- Source: PHP Documentation, php/doc-en, reference/spl/cachingiterator/getcache.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

CachingIterator::getCache

Retrieve the contents of the cache

# Description

    array CachingIterator::getCache()

Retrieve the contents of the cache.

> [!NOTE]
> The `CachingIterator::FULL_CACHE` flag must be being used.

# Parameters

# Return Values

An `array` containing the cache items.

# Errors/Exceptions

Throws a `BadMethodCallException` when the `CachingIterator::FULL_CACHE` flag is not being used.

# Examples

<div class="example">

<div class="title">

CachingIterator::getCache example

</div>

```
<?php
$iterator = new ArrayIterator(array(1, 2, 3));
$cache    = new CachingIterator($iterator, CachingIterator::FULL_CACHE);

$cache->next();
$cache->next();
var_dump($cache->getCache());

$cache->next();
var_dump($cache->getCache());
?>

    
```

    array(2) {
      [0]=>
      int(1)
      [1]=>
      int(2)
    }
    array(3) {
      [0]=>
      int(1)
      [1]=>
      int(2)
      [2]=>
      int(3)
    }

        

</div>
