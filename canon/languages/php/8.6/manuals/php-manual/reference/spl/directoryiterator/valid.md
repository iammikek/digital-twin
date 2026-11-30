<!-- Source: PHP Documentation, php/doc-en, reference/spl/directoryiterator/valid.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

DirectoryIterator::valid

Check whether current DirectoryIterator position is a valid file

# Description

    bool DirectoryIterator::valid()

Check whether current `DirectoryIterator` position is a valid file.

# Parameters

# Return Values

Returns `true` if the position is valid, otherwise `false`

# Examples

<div class="example">

<div class="title">

A DirectoryIterator::valid example

</div>

```
<?php
$iterator = new DirectoryIterator(dirname(__FILE__));

// Loop to end of iterator
while($iterator->valid()) {
    $iterator->next();
}

$iterator->valid(); // FALSE
$iterator->rewind(); 
$iterator->valid(); // TRUE

?>

    
```

</div>

# See Also

DirectoryIterator::current, DirectoryIterator::key, DirectoryIterator::next, DirectoryIterator::rewind, Iterator::valid
