<!-- Source: PHP Documentation, php/doc-en, reference/image/functions/imagecolormatch.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

imagecolormatch

Makes the colors of the palette version of an image more closely match the true color version

# Description

    true imagecolormatch(GdImage $image1, GdImage $image2)

Makes the colors of the palette version of an image more closely match the true color version.

# Parameters

`image1`  
A truecolor image object.

`image2`  
A palette image object pointing to an image that has the same size as `image1`.

# Return Values

# Changelog

| Version | Description |
|----|----|
| 8.0.0 | `image1` and `image2` expect `GdImage` instances now; previously, `resource`s were expected. |

# Examples

<div class="example">

<div class="title">

`imagecolormatch` example

</div>

```
<?php
// Setup the true color and palette images
$im1 = imagecreatefrompng('./gdlogo.png');
$im2 = imagecreate(imagesx($im1), imagesy($im1));

// Add some colors to $im2
$colors   = Array();
$colors[] = imagecolorallocate($im2, 255, 36, 74);
$colors[] = imagecolorallocate($im2, 40, 0, 240);
$colors[] = imagecolorallocate($im2, 82, 100, 255);
$colors[] = imagecolorallocate($im2, 84, 63, 44);

// Match these colors with the true color image
imagecolormatch($im1, $im2);
?>

   
```

</div>

# See Also

imagecreatetruecolor
