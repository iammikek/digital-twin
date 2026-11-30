<!-- Source: PHP Documentation, php/doc-en, reference/image/functions/imagecolorset.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

imagecolorset

Set the color for the specified palette index

# Description

    false imagecolorset(GdImage $image, int $color, int $red, int $green, int $blue, [int $alpha = 0])

This sets the specified index in the palette to the specified color. This is useful for creating flood-fill-like effects in palleted images without the overhead of performing the actual flood-fill.

# Parameters

`color`  
An index in the palette.

`red`  

`green`  

`blue`  

`alpha`  
Value of alpha component.

# Return Values

The function returns `null` on success, .

# Changelog

| Version | Description |
|---------|-------------|

# Examples

<div class="example">

<div class="title">

`imagecolorset` example

</div>

```
<?php
// Create a 300x100 image
$im = imagecreate(300, 100);

// Set the background to be red
imagecolorallocate($im, 255, 0, 0);

// Get the color index for the background
$bg = imagecolorat($im, 0, 0);

// Set the background to be blue
imagecolorset($im, $bg, 0, 0, 255);

// Output the image to the browser
header('Content-Type: image/png');

imagepng($im);
?>

    
```

</div>

# See Also

imagecolorat
