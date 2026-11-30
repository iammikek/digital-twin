<!-- Source: PHP Documentation, php/doc-en, reference/spl/functions/spl-classes.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

spl_classes

Return available SPL classes

# Description

    array spl_classes()

This function returns an array with the current available SPL classes.

# Parameters

# Return Values

Returns an `array` containing the currently available SPL classes.

# Changelog

| Version | Description                        |
|---------|------------------------------------|
| 8.6.0   | This function has been deprecated. |

# Examples

<div class="example">

<div class="title">

`spl_classes` example

</div>

```
<?php

print_r(spl_classes());

?>

    
```

    Array
    (
        [ArrayObject] => ArrayObject
        [ArrayIterator] => ArrayIterator
        [CachingIterator] => CachingIterator
        [RecursiveCachingIterator] => RecursiveCachingIterator
        [DirectoryIterator] => DirectoryIterator
        [FilterIterator] => FilterIterator
        [LimitIterator] => LimitIterator
        [ParentIterator] => ParentIterator
        [RecursiveDirectoryIterator] => RecursiveDirectoryIterator
        [RecursiveIterator] => RecursiveIterator
        [RecursiveIteratorIterator] => RecursiveIteratorIterator
        [SeekableIterator] => SeekableIterator
        [SimpleXMLIterator] => SimpleXMLIterator
    )

        

</div>
