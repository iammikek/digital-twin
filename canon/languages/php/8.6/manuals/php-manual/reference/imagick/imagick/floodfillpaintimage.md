<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagick/floodfillpaintimage.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Imagick::floodFillPaintImage

Changes the color value of any pixel that matches target

# Description

    bool Imagick::floodFillPaintImage(mixed $fill, float $fuzz, mixed $target, int $x, int $y, bool $invert, [int $channel = Imagick::CHANNEL_DEFAULT])

Changes the color value of any pixel that matches target and is an immediate neighbor. This method is a replacement for deprecated `Imagick::paintFloodFillImage`.

# Parameters

`fill`  
ImagickPixel object or a string containing the fill color

`fuzz`  

`target`  
ImagickPixel object or a string containing the target color to paint

`x`  
X start position of the floodfill

`y`  
Y start position of the floodfill

`invert`  
If `true` paints any pixel that does not match the target color.

`channel`  

# Return Values

# Examples

<div class="example">

<div class="title">

Imagick::floodfillPaintImage example

</div>

```
<?php

/* Create new imagick object */
$im = new Imagick();

/* create red, green and blue images */
$im->newImage(100, 50, "red");
$im->newImage(100, 50, "green");
$im->newImage(100, 50, "blue");

/* Append the images into one */
$im->resetIterator();
$combined = $im->appendImages(true);

/* Save the intermediate image for comparison */
$combined->writeImage("floodfillpaint_intermediate.png");

/* The target pixel to paint */
$x = 1;
$y = 1;

/* Get the color we are painting */
$target = $combined->getImagePixelColor($x, $y);

/* Paints pixel in position 1,1 black and all neighboring 
   pixels that match the target color */
$combined->floodfillPaintImage("black", 1, $target, $x, $y, false);

/* Save the result */
$combined->writeImage("floodfillpaint_result.png");
?>

    
```

![Output of example : Imagick::floodfillPaintImage()](en/reference/imagick/figures/floodfillpaint_intermediate.png)

</div>
