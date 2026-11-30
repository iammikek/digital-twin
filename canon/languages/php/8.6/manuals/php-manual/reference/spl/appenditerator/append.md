<!-- Source: PHP Documentation, php/doc-en, reference/spl/appenditerator/append.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

AppendIterator::append

Appends an iterator

# Description

    void AppendIterator::append(Iterator $iterator)

Appends an iterator.

# Parameters

`iterator`  
The iterator to append.

# Return Values

# Examples

<div id="appenditerator.append.examples.basic" class="example">

<div class="title">

AppendIterator::append example

</div>

```
<?php
$array_a = new ArrayIterator(array('a', 'b', 'c'));
$array_b = new ArrayIterator(array('d', 'e', 'f'));

$iterator = new AppendIterator;
$iterator->append($array_a);
$iterator->append($array_b);

foreach ($iterator as $current) {
    echo $current;
}
?>

    
```

    abcdef

        

</div>

# See Also

AppendIterator::\_\_construct
