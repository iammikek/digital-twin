<!-- Source: PHP Documentation, php/doc-en, reference/spl/arrayiterator/rewind.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ArrayIterator::rewind

Rewind array back to the start

# Description

    void ArrayIterator::rewind()

This rewinds the iterator to the beginning.

# Parameters

# Return Values

# Examples

<div class="example">

<div class="title">

`ArrayIterator::rewind` example

</div>

```
<?php
$arrayobject = new ArrayObject();

$arrayobject[] = 'zero';
$arrayobject[] = 'one';
$arrayobject[] = 'two';

$iterator = $arrayobject->getIterator();

$iterator->next();
echo $iterator->key(); //1

$iterator->rewind(); //rewinding to the beginning
echo $iterator->key(); //0
?>

    
```

</div>
