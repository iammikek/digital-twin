<!-- Source: PHP Documentation, php/doc-en, reference/spl/splfileinfo/getextension.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SplFileInfo::getExtension

Gets the file extension

# Description

    string SplFileInfo::getExtension()

Retrieves the file extension.

# Parameters

# Return Values

Returns a `string` containing the file extension, or an empty `string` if the file has no extension.

# Examples

<div class="example">

<div class="title">

`SplFileInfo::getExtension` example

</div>

```
<?php

$info = new SplFileInfo('foo.txt');
var_dump($info->getExtension());

$info = new SplFileInfo('photo.jpg');
var_dump($info->getExtension());

$info = new SplFileInfo('something.tar.gz');
var_dump($info->getExtension());

?>

   
```

    string(3) "txt"
    string(3) "jpg"
    string(2) "gz"

       

</div>

# Notes

> [!NOTE]
> Another way of getting the extension is to use the `pathinfo` function.
>
> <div class="informalexample">
>
> ```
> <?php
> $extension = pathinfo($info->getFilename(), PATHINFO_EXTENSION);
> ?>
>
>     
> ```
>
> </div>

# See Also

SplFileInfo::getFilename

SplFileInfo::getBasename

pathinfo
