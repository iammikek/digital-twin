<!-- Source: PHP Documentation, php/doc-en, reference/spl/splfileinfo/getgroup.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SplFileInfo::getGroup

Gets the file group

# Description

    int SplFileInfo::getGroup()

Gets the file group. The group ID is returned in numerical format.

# Parameters

# Return Values

The group id in numerical format on success, or `false` on failure.

# Errors/Exceptions

Throws `RuntimeException` on error.

# Examples

<div class="example">

<div class="title">

SplFileInfo::getGroup example

</div>

```
<?php
$info = new SplFileInfo('example.jpg');
echo $info->getFilename() . ' belongs to group id ' . $info->getGroup() . "\n";
print_r(posix_getgrgid($info->getGroup()));
?>

    
```

    example.jpg belongs to group id 42
    Array
    (
        [name] => toons
        [passwd] => x
        [members] => Array
            (
                [0] => tom
                [1] => jerry
            )
        [gid] => 42
    )

        

</div>

# See Also

`filegroup`, `posix_getgrgid`
