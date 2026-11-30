<!-- Source: PHP Documentation, php/doc-en, reference/spl/cachingiterator/getflags.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

CachingIterator::getFlags

Get flags used

# Description

    int CachingIterator::getFlags()

Gets the bitmask of the flags used for this `CachingIterator` instance.

# Parameters

# Return Values

Returns a bitmask of the [CachingIterator constants](#cachingiterator.constants). Use the bitwise [&](#language.operators.bitwise) operator to check whether a given flag is set.

# Examples

<div class="example">

<div class="title">

Checking whether a flag is set

</div>

```
<?php
$iterator = new CachingIterator(
    new ArrayIterator(['a', 'b', 'c']),
    CachingIterator::TOSTRING_USE_KEY | CachingIterator::FULL_CACHE
);

var_dump((bool) ($iterator->getFlags() & CachingIterator::FULL_CACHE));
var_dump((bool) ($iterator->getFlags() & CachingIterator::CALL_TOSTRING));
?>

   
```

    bool(true)
    bool(false)

       

</div>

# See Also

CachingIterator::setFlags

CachingIterator::\_\_construct
