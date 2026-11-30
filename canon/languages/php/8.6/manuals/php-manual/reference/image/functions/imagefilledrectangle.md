<!-- Source: PHP Documentation, php/doc-en, reference/image/functions/imagefilledrectangle.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

imagefilledrectangle

Draw a filled rectangle

# Description

    true imagefilledrectangle(GdImage $image, int $x1, int $y1, int $x2, int $y2, int $color)

Creates a rectangle filled with `color` in the given `image` starting at point 1 and ending at point 2. 0, 0 is the top left corner of the image.

# Parameters

`x1`  
x-coordinate for point 1.

`y1`  
y-coordinate for point 1.

`x2`  
x-coordinate for point 2.

`y2`  
y-coordinate for point 2.

`color`  
The fill color.

# Return Values

# Changelog

| Version | Description |
|---------|-------------|

# Examples

<div class="example">

<div class="title">

`imagefilledrectangle` usage

</div>

```
<?php
// Create a 55x30 image
$im = imagecreatetruecolor(55, 30);
$white = imagecolorallocate($im, 255, 255, 255);

// Draw a white rectangle
imagefilledrectangle($im, 4, 4, 50, 25, $white);

// Save the image
imagepng($im, './imagefilledrectangle.png');
?>

    
```

![Output of example : imagefilledrectangle()](en/reference/image/figures/imagefilledrectangle.png)

</div>
