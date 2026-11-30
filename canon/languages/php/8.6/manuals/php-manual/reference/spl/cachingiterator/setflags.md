<!-- Source: PHP Documentation, php/doc-en, reference/spl/cachingiterator/setflags.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

CachingIterator::setFlags

Set the flags for the CachingIterator object

# Description

    void CachingIterator::setFlags(int $flags)

Replaces the flags of the `CachingIterator` with `flags`.

Turning `CachingIterator::FULL_CACHE` on empties the cache; elements are added to it from the next move of the iterator onwards.

# Parameters

`flags`  
A bitmask of the [CachingIterator constants](#cachingiterator.constants). At most one of `CachingIterator::CALL_TOSTRING`, `CachingIterator::TOSTRING_USE_KEY`, `CachingIterator::TOSTRING_USE_CURRENT` and `CachingIterator::TOSTRING_USE_INNER` may be given.

# Return Values

# Errors/Exceptions

Throws a ValueError if `flags` contains more than one of `CachingIterator::CALL_TOSTRING`, `CachingIterator::TOSTRING_USE_KEY`, `CachingIterator::TOSTRING_USE_CURRENT` and `CachingIterator::TOSTRING_USE_INNER`.

Throws an InvalidArgumentException if `CachingIterator::CALL_TOSTRING` or `CachingIterator::TOSTRING_USE_INNER` is currently set and `flags` does not contain it, as these flags cannot be unset.

# Changelog

| Version | Description |
|----|----|
| 8.0.0 | Now throws a ValueError if `flags` contains more than one of the string conversion flags; previously, an InvalidArgumentException was thrown. |

# Examples

<div class="example">

<div class="title">

Turning on the full cache

</div>

```
<?php
$iterator = new CachingIterator(new ArrayIterator(['a', 'b', 'c']), 0);
$iterator->setFlags(CachingIterator::FULL_CACHE);

foreach ($iterator as $value) {
    // ...
}

var_dump($iterator->getCache());
?>

   
```

    array(3) {
      [0]=>
      string(1) "a"
      [1]=>
      string(1) "b"
      [2]=>
      string(1) "c"
    }

       

</div>

# See Also

CachingIterator::getFlags

CachingIterator::\_\_construct
