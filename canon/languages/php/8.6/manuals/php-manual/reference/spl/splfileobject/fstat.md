<!-- Source: PHP Documentation, php/doc-en, reference/spl/splfileobject/fstat.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SplFileObject::fstat

Gets information about the file

# Description

    array SplFileObject::fstat()

Gathers the statistics of the file. Behaves identically to `fstat`.

# Parameters

# Return Values

Returns an array with the statistics of the file; the format of the array is described in detail on the `stat` manual page.

# Examples

<div class="example">

<div class="title">

SplFileObject::fstat example

</div>

```
<?php
$file = new SplFileObject("/etc/passwd");
$stat = $file->fstat();

// Print only the associative part
print_r(array_slice($stat, 13));

?>

    
```

    Array
    (
        [dev] => 771
        [ino] => 488704
        [mode] => 33188
        [nlink] => 1
        [uid] => 0
        [gid] => 0
        [rdev] => 0
        [size] => 1114
        [atime] => 1061067181
        [mtime] => 1056136526
        [ctime] => 1056136526
        [blksize] => 4096
        [blocks] => 8
    )

        

</div>

# See Also

`fstat`, `stat`
