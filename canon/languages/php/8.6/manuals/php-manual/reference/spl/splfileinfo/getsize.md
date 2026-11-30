<!-- Source: PHP Documentation, php/doc-en, reference/spl/splfileinfo/getsize.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SplFileInfo::getSize

Gets file size

# Description

    int SplFileInfo::getSize()

Returns the filesize in bytes for the file referenced.

# Parameters

# Return Values

The filesize in bytes on success, or `false` on failure.

If the file is a symbolic link, the size of the target is returned. If the target does not exist, a RuntimeException is thrown. To obtain the size of the symbolic link itself, use the `size` element of the array returned by `lstat`.

# Errors/Exceptions

A `RuntimeException` will be thrown if the file does not exist or an error occurs.

# Examples

<div class="example">

<div class="title">

SplFileInfo::getSize example

</div>

```
<?php
$info = new SplFileInfo('example.jpg');
echo $info->getFilename() . " " . $info->getSize();
?>

    
```

    example.jpg 15385

        

</div>

# See Also

`filesize`, `lstat`
