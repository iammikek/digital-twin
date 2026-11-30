<!-- Source: PHP Documentation, php/doc-en, reference/spl/directoryiterator/getfilename.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

DirectoryIterator::getFilename

Return file name of current DirectoryIterator item

# Description

    string DirectoryIterator::getFilename()

Get the file name of the current `DirectoryIterator` item.

# Parameters

# Return Values

Returns the file name of the current `DirectoryIterator` item.

# Examples

<div class="example">

<div class="title">

A DirectoryIterator::getFilename example

</div>

This example will list the contents of the directory containing the script.

```
<?php
$dir = new DirectoryIterator(dirname(__FILE__));
foreach ($dir as $fileinfo) {
    echo $fileinfo->getFilename() . "\n";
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

DirectoryIterator::getBasename, DirectoryIterator::getPath, DirectoryIterator::getPathname, `pathinfo`
