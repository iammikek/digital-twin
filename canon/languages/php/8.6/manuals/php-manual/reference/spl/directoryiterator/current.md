<!-- Source: PHP Documentation, php/doc-en, reference/spl/directoryiterator/current.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

DirectoryIterator::current

Return the current DirectoryIterator item

# Description

    mixed DirectoryIterator::current()

Get the current `DirectoryIterator` item.

# Parameters

# Return Values

The current `DirectoryIterator` item.

# Examples

<div class="example">

<div class="title">

A DirectoryIterator::current example

</div>

This example will list the contents of the directory containing the script.

```
<?php
$iterator = new DirectoryIterator(__DIR__);
while($iterator->valid()) {
    $file = $iterator->current();
    echo $iterator->key() . " => " . $file->getFilename() . "\n";
    $iterator->next();
}
?>

    
```

    0 => .
    1 => ..
    2 => apple.jpg
    3 => banana.jpg
    4 => index.php
    5 => pear.jpg

        

</div>

# See Also

DirectoryIterator::key, DirectoryIterator::next, DirectoryIterator::rewind, DirectoryIterator::valid, Iterator::current
