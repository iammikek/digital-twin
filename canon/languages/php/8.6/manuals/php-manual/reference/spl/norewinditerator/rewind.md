<!-- Source: PHP Documentation, php/doc-en, reference/spl/norewinditerator/rewind.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

NoRewindIterator::rewind

Prevents the rewind operation on the inner iterator

# Description

    void NoRewindIterator::rewind()

Prevents the rewind operation on the inner iterator.

# Parameters

# Return Values

# Examples

<div class="example">

<div class="title">

`NoRewindIterator::rewind` example

</div>

This example demonstrates that calling rewind on a NoRewindIterator object has no effect.

```
<?php
$fruits = array("lemon", "orange", "apple", "pear");

$noRewindIterator = new NoRewindIterator(new ArrayIterator($fruits));

echo $noRewindIterator->current() . "\n";
$noRewindIterator->next();
// now rewind the iterator (nothing should happen)
$noRewindIterator->rewind();
echo $noRewindIterator->current() . "\n";
?>

    
```

    lemon
    orange

        

</div>
