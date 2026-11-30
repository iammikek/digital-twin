<!-- Source: PHP Documentation, php/doc-en, reference/spl/arrayiterator/next.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ArrayIterator::next

Move to next entry

# Description

    void ArrayIterator::next()

Moves the iterator to the next entry.

# Parameters

# Return Values

# Examples

<div class="example">

<div class="title">

`ArrayIterator::next` example

</div>

```
<?php
$arrayobject = new ArrayObject();

$arrayobject[] = 'zero';
$arrayobject[] = 'one';

$iterator = $arrayobject->getIterator();

while($iterator->valid()) {
    echo $iterator->key() . ' => ' . $iterator->current() . "\n";

    $iterator->next();
}
?>

    
```

    0 => zero
    1 => one

        

</div>
