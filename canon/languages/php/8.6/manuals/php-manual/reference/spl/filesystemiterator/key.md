<!-- Source: PHP Documentation, php/doc-en, reference/spl/filesystemiterator/key.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

FilesystemIterator::key

Retrieve the key for the current file

# Description

    string FilesystemIterator::key()

# Parameters

# Return Values

Returns the pathname or filename depending on the set flags. See the [FilesystemIterator constants](#filesystemiterator.constants).

# Examples

<div class="example">

<div class="title">

FilesystemIterator::key example

</div>

This example will list the contents of the directory containing the script.

```
<?php
$iterator = new FilesystemIterator(dirname(__FILE__), FilesystemIterator::KEY_AS_FILENAME);
foreach ($iterator as $fileinfo) {
    echo $iterator->key() . "\n";
}
?>

    
```

    .
    ..
    apple.jpg
    banana.jpg
    example.php

        

</div>

# See Also

[FilesystemIterator constants](#filesystemiterator.constants), DirectoryIterator::key, DirectoryIterator::getFilename, DirectoryIterator::getPathname
