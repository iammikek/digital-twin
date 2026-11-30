<!-- Source: PHP Documentation, php/doc-en, reference/zip/ziparchive/registerprogresscallback.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ZipArchive::registerProgressCallback

Register a callback to provide updates during archive close.

# Description

    bool ZipArchive::registerProgressCallback(float $rate, callable $callback)

Register a `callback` function to provide updates during archive close.

# Parameters

`rate`  
Change between each call of the callback (from 0.0 to 1.0).

`callback`  
This function will receive the current `state` as a `float` (from 0.0 to 1.0).

# Return Values

# Examples

This example creates a ZIP file archive `php.zip` and show progression.

<div class="example">

<div class="title">

Archive a file

</div>

```
$zip = new ZipArchive();
if ($zip->open('php.zip', ZipArchive::CREATE | ZipArchive::OVERWRITE)) {
    $zip->addFile(PHP_BINARY, 'php');
    $zip->registerProgressCallback(0.05, function ($r) {
        printf("%d%%\n", $r * 100);
    });
    $zip->close();
}

     
```

</div>

# Notes

> [!NOTE]
> This function is only available if built against libzip ≥ 1.3.0.

# See Also

ZipArchive::registerCancelCallback
