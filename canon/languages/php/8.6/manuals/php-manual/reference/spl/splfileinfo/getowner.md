<!-- Source: PHP Documentation, php/doc-en, reference/spl/splfileinfo/getowner.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SplFileInfo::getOwner

Gets the owner of the file

# Description

    int SplFileInfo::getOwner()

Gets the file owner. The owner ID is returned in numerical format.

# Parameters

# Return Values

The owner id in numerical format on success, or `false` on failure.

# Errors/Exceptions

Throws `RuntimeException` on error.

# Examples

<div class="example">

<div class="title">

SplFileInfo::getOwner example

</div>

```
<?php
$info = new SplFileInfo('example.jpg');
echo $info->getFilename() . ' belongs to owner id ' . $info->getOwner() . "\n";
print_r(posix_getpwuid($info->getOwner()));
?>

    
```

    example.jpg belongs to user id 501
    Array
    (
        [name] => tom
        [passwd] => x
        [uid] => 501
        [gid] => 42
        [gecos] => Tom Cat
        [dir] => /home/tom
        [shell] => /bin/bash
    )

        

</div>

# See Also

`posix_getpwuid`, SplFileInfo::getGroup
