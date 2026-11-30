<!-- Source: PHP Documentation, php/doc-en, reference/spl/splfileinfo/getperms.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SplFileInfo::getPerms

Gets file permissions

# Description

    int SplFileInfo::getPerms()

Gets the file permissions for the file.

# Parameters

# Return Values

Returns the file permissions on success, or `false` on failure.

# Examples

<div class="example">

<div class="title">

`SplFileInfo::getPerms` example

</div>

```
<?php
$info = new SplFileInfo('/tmp');
echo substr(sprintf('%o', $info->getPerms()), -4);

$info = new SplFileInfo(__FILE__);
echo substr(sprintf('%o', $info->getPerms()), -4);
?>

    
```

    1777
    0644

        

</div>
