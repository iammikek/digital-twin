<!-- Source: PHP Documentation, php/doc-en, reference/phar/Phar/count.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Phar::count

Returns the number of entries (files) in the Phar archive

# Description

    int Phar::count([int $mode = COUNT_NORMAL])

# Parameters

`mode`  
`mode` is an integer value specifying the counting mode to be used. By default, it is set to `COUNT_NORMAL`, which counts only the number of items in the archive that have not been deleted or hidden. When set to `COUNT_RECURSIVE`, it counts all items in the archive, including those that have been deleted or hidden.

# Return Values

The number of files contained within this phar, or `0` (the number zero) if none.

# Examples

<div class="example">

<div class="title">

A `Phar::count` example

</div>

```
<?php
// make sure it doesn't exist
@unlink('brandnewphar.phar');
try {
    $p = new Phar(dirname(__FILE__) . '/brandnewphar.phar', 0, 'brandnewphar.phar');
} catch (Exception $e) {
    echo 'Could not create phar:', $e;
}
echo 'The new phar has ' . $p->count() . " entries\n";
$p['file.txt'] = 'hi';
echo 'The new phar has ' . $p->count() . " entries\n";
?>

    
```

    The new phar has 0 entries
    The new phar has 1 entries

        

</div>
