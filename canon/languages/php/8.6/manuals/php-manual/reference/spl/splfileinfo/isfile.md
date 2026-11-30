<!-- Source: PHP Documentation, php/doc-en, reference/spl/splfileinfo/isfile.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SplFileInfo::isFile

Tells if the object references a regular file

# Description

    bool SplFileInfo::isFile()

Checks if the file referenced by this SplFileInfo object exists and is a regular file.

# Parameters

# Return Values

Returns `true` if the file exists and is a regular file (not a link), `false` otherwise.

# Examples

<div class="example">

<div class="title">

`SplFileInfo::isFile` example

</div>

```
<?php
$info = new SplFileInfo(__FILE__);
var_dump($info->isFile());

$info = new SplFileInfo(dirname(__FILE__));
var_dump($info->isFile());
?>

    
```

    bool(true)
    bool(false)

        

</div>
