<!-- Source: PHP Documentation, php/doc-en, reference/image/functions/imagecrop.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

imagecrop

Crop an image to the given rectangle

# Description

    GdImage imagecrop(GdImage $image, array $rectangle)

Crops an image to the given rectangular area and returns the resulting image. The given `image` is not modified.

# Parameters

`rectangle`  
The cropping rectangle as `array` with keys `x`, `y`, `width` and `height`.

# Return Values

Return cropped image object on success.

# Changelog

| Version | Description |
|----|----|
| 8.0.0 | On success, this function returns a `GDImage` instance now; previously, a `resource` was returned. |

# Examples

<div id="imagecrop.example.basic" class="example">

<div class="title">

`imagecrop` example

</div>

This example shows how to crop an image to a square area.

```
<?php
$im = imagecreatefrompng('example.png');
$size = min(imagesx($im), imagesy($im));
$im2 = imagecrop($im, ['x' => 0, 'y' => 0, 'width' => $size, 'height' => $size]);
if ($im2 !== FALSE) {
    imagepng($im2, 'example-cropped.png');
}
?>

   
```

</div>

# See Also

imagecropauto
