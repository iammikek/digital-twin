<!-- Source: PHP Documentation, php/doc-en, reference/image/functions/imagecreatefromxbm.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

imagecreatefromxbm

# Description

    GdImage imagecreatefromxbm(string $filename)

`imagecreatefromxbm` returns an image identifier representing the image obtained from the given filename.

# Parameters

`filename`  
Path to the XBM image.

# Return Values

# Changelog

| Version | Description |
|----|----|
| 8.0.0 | On success, this function returns a `GDImage` instance now; previously, a `resource` was returned. |

# Examples

<div class="example">

<div class="title">

Convert an XBM image to a png image using `imagecreatefromxbm`

</div>

```
<?php
// Load the xbm file
$xbm = imagecreatefromxbm('./example.xbm');

// Convert it to a png file
imagepng($xbm, './example.png');
?>

    
```

</div>
