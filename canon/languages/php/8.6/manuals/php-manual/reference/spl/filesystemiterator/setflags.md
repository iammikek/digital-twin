<!-- Source: PHP Documentation, php/doc-en, reference/spl/filesystemiterator/setflags.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

FilesystemIterator::setFlags

Sets handling flags

# Description

    void FilesystemIterator::setFlags(int $flags)

Sets handling flags.

# Parameters

`flags`  
The handling flags to set. See the [FilesystemIterator constants](#filesystemiterator.constants).

# Return Values

# Examples

<div class="example">

<div class="title">

FilesystemIterator::key example

</div>

This example demonstrates the difference between the [FilesystemIterator::KEY_AS_PATHNAME](#filesystemiterator.constants.key-as-pathname) and [FilesystemIterator::KEY_AS_FILENAME](#filesystemiterator.constants.key-as-filename) flags.

```
<?php
$iterator = new FilesystemIterator(dirname(__FILE__), FilesystemIterator::KEY_AS_PATHNAME);
echo "Key as Pathname:\n";
foreach ($iterator as $key => $fileinfo) {
    echo $key . "\n";
}

$iterator->setFlags(FilesystemIterator::KEY_AS_FILENAME);
echo "\nKey as Filename:\n";
foreach ($iterator as $key => $fileinfo) {
    echo $key . "\n";
}
?>

    
```

    Key as Pathname:
    /www/examples/.
    /www/examples/..
    /www/examples/apple.jpg
    /www/examples/banana.jpg
    /www/examples/example.php

    Key as Filename:
    .
    ..
    apple.jpg
    banana.jpg
    example.php

        

</div>

# See Also

FilesystemIterator::\_\_construct, FilesystemIterator::getFlags
