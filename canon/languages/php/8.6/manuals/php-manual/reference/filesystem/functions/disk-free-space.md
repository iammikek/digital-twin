<!-- Source: PHP Documentation, php/doc-en, reference/filesystem/functions/disk-free-space.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

disk_free_space

Returns available space on filesystem or disk partition

# Description

    float disk_free_space(string $directory)

Given a string containing a directory, this function will return the number of bytes available on the corresponding filesystem or disk partition.

# Parameters

`directory`  
A directory of the filesystem or disk partition.

> [!NOTE]
> Given a file name instead of a directory, the behaviour of the function is unspecified and may differ between operating systems and PHP versions.

# Return Values

Returns the number of available bytes as a float .

# Examples

<div class="example">

<div class="title">

`disk_free_space` example

</div>

```
<?php
// $df contains the number of bytes available on "/"
$df = disk_free_space("/");

// On Windows:
$df_c = disk_free_space("C:");
$df_d = disk_free_space("D:");
?>

    
```

</div>

# Notes

# See Also

`disk_total_space`
