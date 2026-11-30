<!-- Source: PHP Documentation, php/doc-en, reference/spl/arrayobject/getiterator.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ArrayObject::getIterator

Create a new iterator from an ArrayObject instance

# Description

    Iterator ArrayObject::getIterator()

Create a new Iterator (default is `ArrayIterator`) from an `ArrayObject` instance.

# Parameters

# Return Values

An iterator from an `ArrayObject`.

# Examples

<div class="example">

<div class="title">

`ArrayObject::getIterator` example

</div>

```
<?php

$array = [
    '1' => 'one',
    '2' => 'two',
    '3' => 'three',
];

$arrayobject = new ArrayObject($array);

$iterator = $arrayobject->getIterator();

while ($iterator->valid()) {
    echo $iterator->key() . ' => ' . $iterator->current() . "\n";

    $iterator->next();
}

?>

    
```

    1 => one
    2 => two
    3 => three

        

</div>
