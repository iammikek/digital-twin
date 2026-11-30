<!-- Source: PHP Documentation, php/doc-en, reference/spl/splfileinfo/getctime.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SplFileInfo::getCTime

Gets the inode change time

# Description

    int SplFileInfo::getCTime()

Returns the inode change time for the file. The time returned is a Unix timestamp.

# Parameters

# Return Values

The last change time, in a Unix timestamp on success, or `false` on failure.

# Errors/Exceptions

Throws `RuntimeException` on error.

# Examples

<div class="example">

<div class="title">

SplFileInfo::getCTime example

</div>

```
<?php
$info = new SplFileInfo('example.jpg');
echo 'Last changed at ' . date('g:i a', $info->getCTime());
?>

    
```

    Last changed at 1:49 pm

        

</div>

# See Also

`filectime`, SplFileInfo::getATime, SplFileInfo::getMTime
