<!-- Source: PHP Documentation, php/doc-en, reference/spl/infiniteiterator/construct.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

InfiniteIterator::\_\_construct

Constructs an InfiniteIterator

# Description

<div data-wrapper="1" role="InfiniteIterator">

public

</div>

<div data-wrapper="1" role="InfiniteIterator">

InfiniteIterator::\_\_construct

</div>

<div data-wrapper="1" role="InfiniteIterator">

Iterator

</div>

<div data-wrapper="1" role="InfiniteIterator">

iterator

</div>

Constructs an `InfiniteIterator` from an `Iterator`.

# Parameters

`iterator`  
The iterator to infinitely iterate over.

# Examples

<div class="example">

<div class="title">

`InfiniteIterator::__construct` example

</div>

```
<?php
$arrayit  = new ArrayIterator(array('cat','dog'));
$infinite = new InfiniteIterator($arrayit);
$limit    = new LimitIterator($infinite, 0, 7);
foreach($limit as $value)
{
    echo "$value\n";
}
?>

    
```

    cat
    dog
    cat
    dog
    cat
    dog
    cat

        

</div>

# See Also

InfiniteIterator::next
