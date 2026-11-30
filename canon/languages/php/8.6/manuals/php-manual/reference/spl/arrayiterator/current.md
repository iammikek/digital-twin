<!-- Source: PHP Documentation, php/doc-en, reference/spl/arrayiterator/current.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ArrayIterator::current

Return current array entry

# Description

    mixed ArrayIterator::current()

Get the current `array` entry.

# Parameters

# Return Values

The current `array` entry.

# Examples

<div class="example">

<div class="title">

`ArrayIterator::current` example

</div>

```
<?php
$array = array('1' => 'one',
               '2' => 'two',
               '3' => 'three');

$arrayobject = new ArrayObject($array);

for($iterator = $arrayobject->getIterator();
    $iterator->valid();
    $iterator->next()) {

    echo $iterator->key() . ' => ' . $iterator->current() . "\n";
}
?>

    
```

    1 => one
    2 => two
    3 => three

        

</div>
