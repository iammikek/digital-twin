<!-- Source: PHP Documentation, php/doc-en, reference/zip/ziparchive/registercancelcallback.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ZipArchive::registerCancelCallback

Register a callback to allow cancellation during archive close.

# Description

    bool ZipArchive::registerCancelCallback(callable $callback)

Register a `callback` function to allow cancellation during archive close.

# Parameters

`callback`  
If this function return 0 operation will continue, other value it will be cancelled.

# Return Values

# Examples

This example creates a ZIP file archive `php.zip` and cancel operation on some run condition.

<div class="example">

<div class="title">

Archive a file

</div>

```
<?php
$zip = new ZipArchive();
if ($zip->open('php.zip', ZipArchive::CREATE | ZipArchive::OVERWRITE)) {
    $zip->addFile(PHP_BINARY, 'php');
    $zip->registerCancelCallback(function () {
        return ($someruncondition ? -1 : 0);
    });
    $zip->close();
}

     
```

</div>

# Notes

> [!NOTE]
> This function is only available if built against libzip ≥ 1.6.0.

# See Also

ZipArchive::registerProgressCallback
