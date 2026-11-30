<!-- Source: PHP Documentation, php/doc-en, reference/spl/filesystemiterator/rewind.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

FilesystemIterator::rewind

Rewinds back to the beginning

# Description

    void FilesystemIterator::rewind()

Rewinds the directory back to the start.

# Parameters

# Return Values

# Examples

<div class="example">

<div class="title">

FilesystemIterator::rewind example

</div>

```
<?php
$iterator = new FilesystemIterator(dirname(__FILE__), FilesystemIterator::KEY_AS_FILENAME);

echo $iterator->key() . "\n";

$iterator->next();
echo $iterator->key() . "\n";

$iterator->rewind();
echo $iterator->key() . "\n";
?>

    
```

    apple.jpg
    banana.jpg
    apple.jpg

        

</div>

# See Also

DirectoryIterator::rewind
