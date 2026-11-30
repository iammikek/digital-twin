<!-- Source: PHP Documentation, php/doc-en, reference/spl/directoryiterator/rewind.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

DirectoryIterator::rewind

Rewind the DirectoryIterator back to the start

# Description

    void DirectoryIterator::rewind()

Rewind the `DirectoryIterator` back to the start.

# Parameters

# Return Values

# Examples

<div class="example">

<div class="title">

DirectoryIterator::rewind example

</div>

```
<?php
$iterator = new DirectoryIterator(dirname(__FILE__));

$iterator->next();
echo $iterator->key(); //1

$iterator->rewind(); //rewinding to the beginning
echo $iterator->key(); //0
?>

    
```

</div>

# See Also

DirectoryIterator::current, DirectoryIterator::key, DirectoryIterator::next, DirectoryIterator::valid, Iterator::rewind
