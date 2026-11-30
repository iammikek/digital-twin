<!-- Source: PHP Documentation, php/doc-en, reference/spl/splfileinfo/getpathinfo.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SplFileInfo::getPathInfo

Gets an SplFileInfo object for the path

# Description

    SplFileInfo SplFileInfo::getPathInfo([string $class = null])

Gets an `SplFileInfo` object for the parent of the current file.

# Parameters

`class`  
Name of an `SplFileInfo` derived class to use, or itself if `null`.

# Return Values

Returns an `SplFileInfo` object for the parent path of the file on success, or `null` on failure.

# Changelog

| Version | Description              |
|---------|--------------------------|
| 8.0.0   | `class` is now nullable. |

# Examples

<div class="example">

<div class="title">

`SplFileInfo::getPathInfo` example

</div>

```
<?php
$info = new SplFileInfo('/usr/bin/php');
$parent_info = $info->getPathInfo();
var_dump($parent_info->getRealPath());
?>

    
```

    string(8) "/usr/bin"

        

</div>

# See Also

SplFileInfo::setInfoClass
