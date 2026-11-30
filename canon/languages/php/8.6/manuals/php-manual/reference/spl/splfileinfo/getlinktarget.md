<!-- Source: PHP Documentation, php/doc-en, reference/spl/splfileinfo/getlinktarget.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SplFileInfo::getLinkTarget

Gets the target of a link

# Description

    string SplFileInfo::getLinkTarget()

Gets the target of a filesystem link.

> [!NOTE]
> The target may not be the real path on the filesystem. Use SplFileInfo::getRealPath to determine the true path on the filesystem.

# Parameters

# Return Values

Returns the target of the filesystem link on success, or `false` on failure.

# Errors/Exceptions

Throws `RuntimeException` on error.

# Examples

<div class="example">

<div class="title">

`SplFileInfo::getLinkTarget` example

</div>

```
<?php
$info = new SplFileInfo('/Users/bbieber/workspace');
if ($info->isLink()) {
    var_dump($info->getLinkTarget());
    var_dump($info->getRealPath());
}
?>

    
```

    string(19) "Documents/workspace"
    string(34) "/Users/bbieber/Documents/workspace"

        

</div>

# See Also

SplFileInfo::isLink, SplFileInfo::getRealPath
