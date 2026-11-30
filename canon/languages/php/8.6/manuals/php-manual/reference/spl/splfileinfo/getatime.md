<!-- Source: PHP Documentation, php/doc-en, reference/spl/splfileinfo/getatime.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SplFileInfo::getATime

Gets last access time of the file

# Description

    int SplFileInfo::getATime()

Gets the last access time for the file.

# Parameters

# Return Values

Returns the time the file was last accessed on success, or `false` on failure.

# Errors/Exceptions

Throws `RuntimeException` on error.

# Examples

<div class="example">

<div class="title">

SplFileInfo::getATime example

</div>

```
<?php
$info = new SplFileInfo('example.jpg');
echo 'Last accessed at ' . date('g:i a', $info->getATime());
?>

    
```

    Last accessed at 1:49 pm

        

</div>

# See Also

`fileatime`, SplFileInfo::getCTime, SplFileInfo::getMTime
