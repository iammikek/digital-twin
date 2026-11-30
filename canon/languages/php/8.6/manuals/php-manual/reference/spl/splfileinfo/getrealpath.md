<!-- Source: PHP Documentation, php/doc-en, reference/spl/splfileinfo/getrealpath.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SplFileInfo::getRealPath

Gets absolute path to file

# Description

    string SplFileInfo::getRealPath()

This method expands all symbolic links, resolves relative references and returns the real path to the file.

# Parameters

# Return Values

Returns the path to the file, or `false` if the file does not exist.

# Examples

<div class="example">

<div class="title">

`SplFileInfo::getRealPath` example

</div>

```
<?php
$info = new SplFileInfo('/..//./../../'.__FILE__);
var_dump($info->getRealPath());

$info = new SplFileInfo('/tmp');
var_dump($info->getRealPath());

$info = new SplFileInfo('/I/Do/Not/Exist');
var_dump($info->getRealPath());

$info = new SplFileInfo('php://output');
var_dump($info->getRealPath());

$info = new SplFileInfo("");
var_dump($info->getRealPath());
?>

    
```

    string(28) "/private/tmp/phptempfile.php" 
    string(12) "/private/tmp"
    bool(false)
    bool(false)
    string(12) "/private/tmp" 

        

</div>

# See Also

SplFileInfo::isLink, realpath
