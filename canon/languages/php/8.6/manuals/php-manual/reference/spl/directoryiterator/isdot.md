<!-- Source: PHP Documentation, php/doc-en, reference/spl/directoryiterator/isdot.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

DirectoryIterator::isDot

Determine if current DirectoryIterator item is '.' or '..'

# Description

    bool DirectoryIterator::isDot()

Determines if the current `DirectoryIterator` item is a directory and either `.` or `..`

# Parameters

# Return Values

`true` if the entry is `.` or `..`, otherwise `false`

# Examples

<div class="example">

<div class="title">

A DirectoryIterator::isDot example

</div>

This example will list all files, omitting the `.` and `..` entries.

```
<?php
$iterator = new DirectoryIterator(dirname(__FILE__));
foreach ($iterator as $fileinfo) {
    if (!$fileinfo->isDot()) {
        echo $fileinfo->getFilename() . "\n";
    }
}
?>

    
```

    apple.jpg
    banana.jpg
    example.php
    pears.jpg

        

</div>

# See Also

DirectoryIterator::getType, DirectoryIterator::isDir, DirectoryIterator::isFile, DirectoryIterator::isLink
