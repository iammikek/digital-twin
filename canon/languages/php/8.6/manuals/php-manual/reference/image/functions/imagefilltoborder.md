<!-- Source: PHP Documentation, php/doc-en, reference/image/functions/imagefilltoborder.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

imagefilltoborder

Flood fill to specific color

# Description

    true imagefilltoborder(GdImage $image, int $x, int $y, int $border_color, int $color)

`imagefilltoborder` performs a flood fill whose border color is defined by `border_color`. The starting point for the fill is `x`, `y` (top left is 0, 0) and the region is filled with color `color`.

# Parameters

`x`  
x-coordinate of start.

`y`  
y-coordinate of start.

`border_color`  
The border color.

`color`  
The fill color.

# Return Values

# Changelog

| Version | Description |
|---------|-------------|

# Examples

<div class="example">

<div class="title">

Filling an ellipse with a color

</div>

```
<?php
// Create the image handle, set the background to white
$im = imagecreatetruecolor(100, 100);
imagefilledrectangle($im, 0, 0, 100, 100, imagecolorallocate($im, 255, 255, 255));

// Draw an ellipse to fill with a black border
imageellipse($im, 50, 50, 50, 50, imagecolorallocate($im, 0, 0, 0));

// Set the border and fill colors
$border = imagecolorallocate($im, 0, 0, 0);
$fill = imagecolorallocate($im, 255, 0, 0);

// Fill the selection
imagefilltoborder($im, 50, 50, $border, $fill);

// Output
header('Content-type: image/png');
imagepng($im);
?>

    
```

![Output of example : Filling an ellipse with a color](en/reference/image/figures/imagefilltoborder.png)

</div>

# Notes

The algorithm does not explicitly remember which pixels have already been set, but rather infers that from the color of the pixel, so it cannot distinguish between freshly set pixels and pixels that are already there. That means choosing any fill color that is already used in the image may yield undesired results.
