<!-- Source: PHP Documentation, php/doc-en, reference/image/functions/image-type-to-extension.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

image_type_to_extension

Get file extension for image type

# Description

    string image_type_to_extension(int $image_type, [bool $include_dot = true])

Returns the extension for the given `IMAGETYPE_*` constant.

# Parameters

`image_type`  
One of the `IMAGETYPE_*` constant.

`include_dot`  
Whether to prepend a dot to the extension or not. Default to `true`.

# Return Values

A string with the extension corresponding to the given image type, .

# Changelog

| Version | Description |
|----|----|
| 8.5.0 | Added support for `IMAGETYPE_HEIF` (`.heif`) and, if the [libxml](#book.libxml) extension is loaded, `IMAGETYPE_SVG` (`.svg`). |

# Examples

<div class="example">

<div class="title">

`image_type_to_extension` example

</div>

```
<?php
// Create image instance
$im = imagecreatetruecolor(100, 100);

// Save image
imagepng($im, './test' . image_type_to_extension(IMAGETYPE_PNG));
?>

    
```

</div>

# Notes
