<!-- Source: PHP Documentation, php/doc-en, reference/image/functions/imagecreatefrombmp.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

imagecreatefrombmp

# Description

    GdImage imagecreatefrombmp(string $filename)

`imagecreatefrombmp` returns an image identifier representing the image obtained from the given filename.

# Parameters

`filename`  
Path to the BMP image.

# Return Values

# Changelog

| Version | Description |
|----|----|
| 8.0.0 | On success, this function returns a `GDImage` instance now; previously, a `resource` was returned. |

# Examples

<div class="example">

<div class="title">

Convert an BMP image to a PNG image using `imagecreatefrombmp`

</div>

```
<?php
// Load the BMP file
$im = imagecreatefrombmp('./example.bmp');

// Convert it to a PNG file with default settings
imagepng($im, './example.png');
?>

    
```

</div>
