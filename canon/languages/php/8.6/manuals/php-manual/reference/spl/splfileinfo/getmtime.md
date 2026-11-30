<!-- Source: PHP Documentation, php/doc-en, reference/spl/splfileinfo/getmtime.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SplFileInfo::getMTime

Gets the last modified time

# Description

    int SplFileInfo::getMTime()

Returns the time when the contents of the file were changed. The time returned is a Unix timestamp.

# Parameters

# Return Values

Returns the last modified time for the file, in a Unix timestamp on success, or `false` on failure.

# Examples

<div class="example">

<div class="title">

SplFileInfo::getMTime example

</div>

```
<?php
$info = new SplFileInfo('example.jpg');
echo 'Last modified at ' . date('g:i a', $info->getMTime());
?>

    
```

    Last modified at 1:49 pm

        

</div>

# See Also

`filemtime`, SplFileInfo::getATime, SplFileInfo::getCTime
