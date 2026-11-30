<!-- Source: PHP Documentation, php/doc-en, reference/spl/directoryiterator/getextension.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

DirectoryIterator::getExtension

Gets the file extension

# Description

    string DirectoryIterator::getExtension()

Retrieves the file extension.

# Parameters

# Return Values

Returns a `string` containing the file extension, or an empty `string` if the file has no extension.

# Examples

<div class="example">

<div class="title">

`DirectoryIterator::getExtension` example

</div>

```
<?php

$directory = new DirectoryIterator(__DIR__);
foreach ($directory as $fileinfo) {
    if ($fileinfo->isFile()) {
        echo $fileinfo->getExtension() . "\n";
    }
}

?>

   
```

    php
    txt
    jpg
    gz

       

</div>

# Notes

> [!NOTE]
> Another way of getting the extension is to use the `pathinfo` function.
>
> <div class="informalexample">
>
> ```
> <?php
> $extension = pathinfo($fileinfo->getFilename(), PATHINFO_EXTENSION);
> ?>
>
>     
> ```
>
> </div>

# See Also

DirectoryIterator::getFilename

DirectoryIterator::getBasename

pathinfo
