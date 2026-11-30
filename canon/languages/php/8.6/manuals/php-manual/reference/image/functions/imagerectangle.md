<!-- Source: PHP Documentation, php/doc-en, reference/image/functions/imagerectangle.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

imagerectangle

Draw a rectangle

# Description

    true imagerectangle(GdImage $image, int $x1, int $y1, int $x2, int $y2, int $color)

`imagerectangle` creates a rectangle starting at the specified coordinates. 0, 0 is the top left corner of the image.

# Parameters

`x1`  
Upper left x coordinate.

`y1`  
Upper left y coordinate.

`x2`  
Bottom right x coordinate.

`y2`  
Bottom right y coordinate.

`color`  

# Return Values

# Changelog

| Version | Description |
|---------|-------------|

# Examples

<div class="example">

<div class="title">

Simple `imagerectangle` example

</div>

```
<?php
// Create a 200 x 200 image
$canvas = imagecreatetruecolor(200, 200);

// Allocate colors
$pink = imagecolorallocate($canvas, 255, 105, 180);
$white = imagecolorallocate($canvas, 255, 255, 255);
$green = imagecolorallocate($canvas, 132, 135, 28);

// Draw three rectangles each with its own color
imagerectangle($canvas, 50, 50, 150, 150, $pink);
imagerectangle($canvas, 45, 60, 120, 100, $white);
imagerectangle($canvas, 100, 120, 75, 160, $green);

// Output
header('Content-Type: image/jpeg');
imagejpeg($canvas);
?>

    
```

![Output of example : Simple imagerectangle() example](en/reference/image/figures/imagerectangle.jpg)

</div>
