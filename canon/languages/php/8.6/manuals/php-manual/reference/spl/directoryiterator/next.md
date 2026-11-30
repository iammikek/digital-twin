<!-- Source: PHP Documentation, php/doc-en, reference/spl/directoryiterator/next.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

DirectoryIterator::next

Move forward to next DirectoryIterator item

# Description

    void DirectoryIterator::next()

Move forward to the next `DirectoryIterator` item.

# Parameters

# Return Values

# Examples

<div class="example">

<div class="title">

DirectoryIterator::next example

</div>

List the contents of a directory using a while loop.

```
<?php
$iterator = new DirectoryIterator(dirname(__FILE__));
while($iterator->valid()) {
    echo $iterator->getFilename() . "\n";
    $iterator->next();
}
?>

    
```

    .
    ..
    apple.jpg
    banana.jpg
    index.php
    pear.jpg

        

</div>

# See Also

DirectoryIterator::current, DirectoryIterator::key, DirectoryIterator::rewind, DirectoryIterator::valid, Iterator::next
