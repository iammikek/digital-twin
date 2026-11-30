<!-- Source: PHP Documentation, php/doc-en, reference/spl/limititerator/getposition.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

LimitIterator::getPosition

Return the current position

# Description

    int LimitIterator::getPosition()

Gets the current zero-based position of the inner `Iterator`.

# Parameters

# Return Values

The current position.

# Examples

<div class="example">

<div class="title">

`LimitIterator::getPosition` example

</div>

```
<?php
$fruits = array(
    'a' => 'apple',
    'b' => 'banana',
    'c' => 'cherry',
    'd' => 'damson',
    'e' => 'elderberry'
);
$array_it = new ArrayIterator($fruits);
$limit_it = new LimitIterator($array_it, 2, 3);
foreach ($limit_it as $item) {
    echo $limit_it->getPosition() . ' ' . $item . "\n";
}
?>

    
```

    2 cherry
    3 damson
    4 elderberry

        

</div>

# See Also

FilterIterator::key
