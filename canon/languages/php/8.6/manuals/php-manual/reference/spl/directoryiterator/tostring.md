<!-- Source: PHP Documentation, php/doc-en, reference/spl/directoryiterator/tostring.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

DirectoryIterator::\_\_toString

Get file name as a string

# Description

    string DirectoryIterator::__toString()

Get the file name of the current `DirectoryIterator` item.

# Parameters

# Return Values

Returns the file name of the current `DirectoryIterator` item.

# Examples

<div class="example">

<div class="title">

A DirectoryIterator::\_\_toString example

</div>

This example will list the contents of the directory containing the script.

```
<?php
$dir = new DirectoryIterator(dirname(__FILE__));
foreach ($dir as $fileinfo) {
    echo $fileinfo;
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

DirectoryIterator::getFilename, The [\_\_toString()](#object.tostring) magic method
