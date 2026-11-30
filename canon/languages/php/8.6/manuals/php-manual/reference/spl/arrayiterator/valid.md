<!-- Source: PHP Documentation, php/doc-en, reference/spl/arrayiterator/valid.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ArrayIterator::valid

Check whether array contains more entries

# Description

    bool ArrayIterator::valid()

Checks if the `array` contains any more entries.

# Parameters

# Return Values

Returns `true` if the iterator is valid, otherwise `false`

# Examples

<div class="example">

<div class="title">

`ArrayIterator::valid` example

</div>

```
<?php
$array = array('1' => 'one');

$arrayobject = new ArrayObject($array);
$iterator = $arrayobject->getIterator();

var_dump($iterator->valid()); //bool(true)

$iterator->next(); // advance to the next item

//bool(false) because there is only one array element
var_dump($iterator->valid());
?>

    
```

</div>
