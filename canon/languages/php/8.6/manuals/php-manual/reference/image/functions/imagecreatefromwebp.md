<!-- Source: PHP Documentation, php/doc-en, reference/image/functions/imagecreatefromwebp.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

imagecreatefromwebp

# Description

    GdImage imagecreatefromwebp(string $filename)

`imagecreatefromwebp` returns an image identifier representing the image obtained from the given filename. Note that animated WebP files cannot be read.

# Parameters

`filename`  
Path to the WebP image.

# Return Values

# Changelog

| Version | Description |
|----|----|
| 8.0.0 | On success, this function returns a `GDImage` instance now; previously, a `resource` was returned. |

# Examples

<div class="example">

<div class="title">

Convert an WebP image to a jpeg image using `imagecreatefromwebp`

</div>

```
<?php
// Load the WebP file
$im = imagecreatefromwebp('./example.webp');

// Convert it to a jpeg file with 100% quality
imagejpeg($im, './example.jpeg', 100);
?>

    
```

</div>
