<!-- Source: PHP Documentation, php/doc-en, reference/spl/splfileinfo/islink.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SplFileInfo::isLink

Tells if the file is a link

# Description

    bool SplFileInfo::isLink()

Use this method to check if the file referenced by the SplFileInfo object is a link.

# Parameters

# Return Values

Returns `true` if the file is a link, `false` otherwise.

# Examples

<div class="example">

<div class="title">

`SplFileInfo::isLink` example

</div>

```
<?php
$info = new SplFileInfo('/path/to/symlink');
if ($info->isLink()) {
    echo 'The real path is '.$info->getRealPath();
}
?>

    
```

</div>

# See Also

SplFileInfo::getRealPath
