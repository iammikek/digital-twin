<!-- Source: PHP Documentation, php/doc-en, reference/spl/splfileinfo/getpath.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SplFileInfo::getPath

Gets the path without filename

# Description

    string SplFileInfo::getPath()

Returns the path to the file, omitting the filename and any trailing slash.

# Parameters

# Return Values

Returns the path to the file.

# Examples

<div class="example">

<div class="title">

`SplFileInfo::getPath` example

</div>

```
<?php
$info = new SplFileInfo('/usr/bin/php');
var_dump($info->getPath());


$info = new SplFileInfo('/usr/');
var_dump($info->getPath());?>

    
```

    string(8) "/usr/bin"
    string(4) "/usr"

        

</div>

# See Also

SplFileInfo::getRealPath, SplFileInfo::getFilename, SplFileInfo::getPathInfo
