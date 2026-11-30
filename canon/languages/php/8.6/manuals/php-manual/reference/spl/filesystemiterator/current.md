<!-- Source: PHP Documentation, php/doc-en, reference/spl/filesystemiterator/current.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

FilesystemIterator::current

The current file

# Description

    string FilesystemIterator::current()

Get file information of the current element.

# Parameters

# Return Values

The filename, file information, or \$this depending on the set flags. See the [FilesystemIterator constants](#filesystemiterator.constants).

# Examples

<div class="example">

<div class="title">

FilesystemIterator::current example

</div>

This example will list the contents of the directory containing the script.

```
<?php
$iterator = new FilesystemIterator(__DIR__, FilesystemIterator::CURRENT_AS_PATHNAME);
foreach ($iterator as $fileinfo) {
    echo $iterator->current() . "\n";
}
?>

    
```

    /www/examples/.
    /www/examples/..
    /www/examples/apple.jpg
    /www/examples/banana.jpg
    /www/examples/example.php

        

</div>

# See Also

[FilesystemIterator constants](#filesystemiterator.constants), DirectoryIterator::current, DirectoryIterator::getFileName
