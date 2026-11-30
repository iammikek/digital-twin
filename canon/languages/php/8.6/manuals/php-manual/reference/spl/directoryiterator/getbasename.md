<!-- Source: PHP Documentation, php/doc-en, reference/spl/directoryiterator/getbasename.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

DirectoryIterator::getBasename

Get base name of current DirectoryIterator item

# Description

    string DirectoryIterator::getBasename([string $suffix = ""])

Get the base name of the current `DirectoryIterator` item.

# Parameters

`suffix`  
If the base name ends in `suffix`, this will be cut.

# Return Values

The base name of the current `DirectoryIterator` item.

# Examples

<div class="example">

<div class="title">

A DirectoryIterator::getBasename example

</div>

This example will list the full base name and the base name with suffix `.jpg` removed for the files in the directory containing the script.

```
<?php
$dir = new DirectoryIterator(dirname(__FILE__));
foreach ($dir as $fileinfo) {
    if ($fileinfo->isFile()) {
        echo $fileinfo->getBasename() . "\n";
        echo $fileinfo->getBasename('.jpg') . "\n";
    }
}
?>

    
```

    apple.jpg
    apple
    banana.jpg
    banana
    index.php
    index.php
    pear.jpg
    pear

        

</div>

# See Also

DirectoryIterator::getFilename, DirectoryIterator::getPath, DirectoryIterator::getPathname, `basename`, `pathinfo`
