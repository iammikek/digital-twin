<!-- Source: PHP Documentation, php/doc-en, reference/spl/appenditerator/getiteratorindex.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

AppendIterator::getIteratorIndex

Gets an index of iterators

# Description

    int AppendIterator::getIteratorIndex()

Gets the index of the current inner iterator.

# Parameters

# Return Values

Returns the zero-based, integer index of the current inner iterator if it exists, or `null` otherwise.

# Examples

<div id="appenditerator.getiteratorindex.examples.basic" class="example">

<div class="title">

AppendIterator.getIteratorIndex basic example

</div>

```
<?php
$array_a = new ArrayIterator(array('a' => 'aardwolf', 'b' => 'bear', 'c' => 'capybara'));
$array_b = new ArrayIterator(array('apple', 'orange', 'lemon'));

$iterator = new AppendIterator;
$iterator->append($array_a);
$iterator->append($array_b);

foreach ($iterator as $key => $current) {
    echo $iterator->getIteratorIndex() . '  ' . $key . ' ' . $current . PHP_EOL;
}
?>

    
```

    0  a aardwolf
    0  b bear
    0  c capybara
    1  0 apple
    1  1 orange
    1  2 lemon


        

</div>

# See Also

AppendIterator::getInnerIterator, AppendIterator::getArrayIterator
