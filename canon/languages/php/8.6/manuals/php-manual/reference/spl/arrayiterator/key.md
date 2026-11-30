<!-- Source: PHP Documentation, php/doc-en, reference/spl/arrayiterator/key.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ArrayIterator::key

Return current array key

# Description

    string ArrayIterator::key()

This function returns the current array key

# Parameters

# Return Values

The current `array` key.

# Examples

<div class="example">

<div class="title">

`ArrayIterator::key` example

</div>

```
<?php
$array = array('key' => 'value');

$arrayobject = new ArrayObject($array);
$iterator = $arrayobject->getIterator();

echo $iterator->key(); //key
?>

    
```

</div>
