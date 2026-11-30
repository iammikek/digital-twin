<!-- Source: PHP Documentation, php/doc-en, reference/spl/multipleiterator/getflags.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MultipleIterator::getFlags

Gets the flag information

# Description

    int MultipleIterator::getFlags()

Gets the flags that control how the attached iterators are iterated over.

# Parameters

# Return Values

Returns a bitmask of the [MultipleIterator constants](#multipleiterator.constants). As `MultipleIterator::MIT_NEED_ANY` and `MultipleIterator::MIT_KEYS_NUMERIC` are `0`, use the bitwise [&](#language.operators.bitwise) operator to check for `MultipleIterator::MIT_NEED_ALL` and `MultipleIterator::MIT_KEYS_ASSOC`.

# Examples

<div class="example">

<div class="title">

Checking the flags

</div>

```
<?php
$iterator = new MultipleIterator(MultipleIterator::MIT_NEED_ANY | MultipleIterator::MIT_KEYS_ASSOC);

var_dump((bool) ($iterator->getFlags() & MultipleIterator::MIT_NEED_ALL));
var_dump((bool) ($iterator->getFlags() & MultipleIterator::MIT_KEYS_ASSOC));
?>

   
```

    bool(false)
    bool(true)

       

</div>

# See Also

Flag Constants

MultipleIterator::\_\_construct

MultipleIterator::setFlags
