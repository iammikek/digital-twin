<!-- Source: PHP Documentation, php/doc-en, reference/spl/directoryiterator/key.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

DirectoryIterator::key

Return the key for the current DirectoryIterator item

# Description

    mixed DirectoryIterator::key()

Get the key for the current `DirectoryIterator` item.

# Parameters

# Return Values

The key for the current `DirectoryIterator` item as an `int`.

# Changelog

| Version | Description |
|----|----|
| 8.1.0 | When the iterator is uninitialized, an `Error` is thrown now. Previously, the method returned `false`. |

# Examples

<div class="example">

<div class="title">

A DirectoryIterator::key example

</div>

```
<?php
$dir = new DirectoryIterator(dirname(__FILE__));
foreach ($dir as $fileinfo) {
    if (!$fileinfo->isDot()) {
        echo $fileinfo->key() . " => " . $fileinfo->getFilename() . "\n";
    }
}
?>

    
```

    0 => apple.jpg
    1 => banana.jpg
    2 => index.php
    3 => pear.jpg

        

</div>

# See Also

DirectoryIterator::current, DirectoryIterator::next, DirectoryIterator::rewind, DirectoryIterator::valid, Iterator::key
