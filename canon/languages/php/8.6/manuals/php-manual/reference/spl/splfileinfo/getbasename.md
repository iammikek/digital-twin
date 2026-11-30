<!-- Source: PHP Documentation, php/doc-en, reference/spl/splfileinfo/getbasename.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SplFileInfo::getBasename

Gets the base name of the file

# Description

    string SplFileInfo::getBasename([string $suffix = ""])

This method returns the base name of the file, directory, or link without path info.

> [!CAUTION]
> `SplFileInfo::getBasename` is locale aware, so for it to see the correct basename with multibyte character paths, the matching locale must be set using the `setlocale` function.

# Parameters

`suffix`  
Optional suffix to omit from the base name returned.

# Return Values

Returns the base name without path information.

# Examples

<div class="example">

<div class="title">

`SplFileInfo::getBasename` example

</div>

```
<?php
$info = new SplFileInfo('file.txt');
var_dump($info->getBasename());

$info = new SplFileInfo('/path/to/file.txt');
var_dump($info->getBasename());

$info = new SplFileInfo('/path/to/file.txt');
var_dump($info->getBasename('.txt'));
?>

    
```

    string(8) "file.txt"
    string(8) "file.txt"
    string(4) "file" 

        

</div>

# See Also

SplFileInfo::getFilename
