<!-- Source: PHP Documentation, php/doc-en, reference/filesystem/functions/disk-total-space.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

disk_total_space

Returns the total size of a filesystem or disk partition

# Description

    float disk_total_space(string $directory)

Given a string containing a directory, this function will return the total number of bytes on the corresponding filesystem or disk partition.

# Parameters

`directory`  
A directory of the filesystem or disk partition.

# Return Values

Returns the total number of bytes as a float .

# Examples

<div class="example">

<div class="title">

`disk_total_space` example

</div>

```
<?php
// $ds contains the total number of bytes available on "/"
$ds = disk_total_space("/");

// On Windows:
$ds = disk_total_space("C:");
$ds = disk_total_space("D:");
?>

    
```

</div>

# Notes

# See Also

`disk_free_space`
