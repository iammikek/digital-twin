<!-- Source: PHP Documentation, php/doc-en, reference/spl/splfileinfo/isdir.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SplFileInfo::isDir

Tells if the file is a directory

# Description

    bool SplFileInfo::isDir()

This method can be used to determine if the file is a directory.

# Parameters

# Return Values

Returns `true` if a directory, `false` otherwise.

# Examples

<div class="example">

<div class="title">

`SplFileInfo::isDir` example

</div>

```
<?php
$d = new SplFileInfo(dirname(__FILE__));
var_dump($d->isDir());

$d = new SplFileInfo(__FILE__);
var_dump($d->isDir());
?>

    
```

    bool(true)
    bool(false)

        

</div>
