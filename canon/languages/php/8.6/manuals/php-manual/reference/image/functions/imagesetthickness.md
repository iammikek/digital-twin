<!-- Source: PHP Documentation, php/doc-en, reference/image/functions/imagesetthickness.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

imagesetthickness

Set the thickness for line drawing

# Description

    true imagesetthickness(GdImage $image, int $thickness)

`imagesetthickness` sets the thickness of the lines drawn when drawing rectangles, polygons, arcs etc. to `thickness` pixels.

# Parameters

`thickness`  
Thickness, in pixels.

# Return Values

# Changelog

| Version | Description |
|---------|-------------|

# Examples

<div class="example">

<div class="title">

`imagesetthickness` example

</div>

```
<?php

// Create a 200x100 image
$im = imagecreatetruecolor(200, 100);
$white = imagecolorallocate($im, 0xFF, 0xFF, 0xFF);
$black = imagecolorallocate($im, 0x00, 0x00, 0x00);

// Set the background to be white
imagefilledrectangle($im, 0, 0, 199, 99, $white);

// Set the line thickness to 5
imagesetthickness($im, 5);

// Draw the rectangle
imagerectangle($im, 14, 14, 185, 85, $black);

// Output image to the browser
header('Content-Type: image/png');

imagepng($im);
?>

    
```

![Output of example : imagesetthickness()](en/reference/image/figures/imagesetthickness.png)

</div>
