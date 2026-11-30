<!-- Source: PHP Documentation, php/doc-en, reference/spl/directoryiterator/seek.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

DirectoryIterator::seek

Seek to a DirectoryIterator item

# Description

    void DirectoryIterator::seek(int $offset)

Seek to a given position in the `DirectoryIterator`.

# Parameters

`offset`  
The zero-based numeric position to seek to.

# Return Values

# Examples

<div class="example">

<div class="title">

DirectoryIterator::seek example

</div>

Seek to the fourth item in the directory containing the script. The first two are usually `.` and `..`

```
<?php
$iterator = new DirectoryIterator(dirname(__FILE__));
$iterator->seek(3);
if ($iterator->valid()) {
    echo $iterator->getFilename();
} else {
    echo 'No file at position 3';
}
?>

    
```

</div>

# See Also

DirectoryIterator::rewind, DirectoryIterator::next, SeekableIterator::seek
