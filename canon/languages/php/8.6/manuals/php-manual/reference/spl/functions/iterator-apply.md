<!-- Source: PHP Documentation, php/doc-en, reference/spl/functions/iterator-apply.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

iterator_apply

Call a function for every element in an iterator

# Description

    int iterator_apply(Traversable $iterator, callable $callback, [array $args = null])

Calls a function for every element in an iterator.

# Parameters

`iterator`  
The iterator object to iterate over.

`callback`  
The callback function to call on every element. This function only receives the given `args`, so it is nullary by default. If `count($args) === 3`, for instance, the callback function is ternary.

> [!NOTE]
> The function must return `true` in order to continue iterating over the `iterator`.

`args`  
An `array` of arguments; each element of `args` is passed to the callback `callback` as separate argument.

# Return Values

Returns the iteration count.

# Examples

<div class="example">

<div class="title">

`iterator_apply` example

</div>

```
<?php
function print_caps(Iterator $iterator) {
    echo strtoupper($iterator->current()) . "\n";
    return TRUE;
}

$it = new ArrayIterator(array("Apples", "Bananas", "Cherries"));
iterator_apply($it, "print_caps", array($it));
?>

    
```

    APPLES
    BANANAS
    CHERRIES

        

</div>

# See Also

`array_walk`
