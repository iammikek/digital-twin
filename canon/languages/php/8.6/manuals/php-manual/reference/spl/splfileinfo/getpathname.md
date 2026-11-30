<!-- Source: PHP Documentation, php/doc-en, reference/spl/splfileinfo/getpathname.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SplFileInfo::getPathname

Gets the path to the file

# Description

    string SplFileInfo::getPathname()

Returns the path to the file.

# Parameters

# Return Values

The path to the file.

# Examples

<div class="example">

<div class="title">

`SplFileInfo::getPathname` example

</div>

```
<?php
$info = new SplFileInfo('/usr/bin/php');
var_dump($info->getPathname());
?>

    
```

    string(12) "/usr/bin/php"

        

</div>

# See Also

SplFileInfo::getRealPath
