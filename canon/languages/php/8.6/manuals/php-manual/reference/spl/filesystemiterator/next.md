<!-- Source: PHP Documentation, php/doc-en, reference/spl/filesystemiterator/next.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

FilesystemIterator::next

Move to the next file

# Description

    void FilesystemIterator::next()

Move to the next file.

# Parameters

# Return Values

# Examples

<div class="example">

<div class="title">

FilesystemIterator::next example

</div>

List the contents of a directory using a while loop.

```
<?php
$iterator = new FilesystemIterator(dirname(__FILE__));
while($iterator->valid()) {
    echo $iterator->getFilename() . "\n";
    $iterator->next();
}
?>

    
```

    apple.jpg
    banana.jpg
    example.php

        

</div>

# See Also

DirectoryIterator::next
