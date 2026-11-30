<!-- Source: PHP Documentation, php/doc-en, reference/image/functions/imagedashedline.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

imagedashedline

Draw a dashed line

# Description

    true imagedashedline(GdImage $image, int $x1, int $y1, int $x2, int $y2, int $color)

This function is deprecated. Use combination of `imagesetstyle` and `imageline` instead. 0, 0 is the top left corner of the image.

# Parameters

`x1`  
x-coordinate of the first point.

`y1`  
y-coordinate of the first point.

`x2`  
x-coordinate of the second point.

`y2`  
y-coordinate of the second point.

`color`  
The fill color.

# Return Values

# Changelog

| Version | Description |
|---------|-------------|

# Examples

<div class="example">

<div class="title">

`imagedashedline` example

</div>

```
<?php
// Create a 100x100 image
$im = imagecreatetruecolor(100, 100);
$white = imagecolorallocate($im, 0xFF, 0xFF, 0xFF);

// Draw a vertical dashed line
imagedashedline($im, 50, 25, 50, 75, $white);

// Save the image
imagepng($im, './dashedline.png');
?>

    
```

![Output of example : imagedashedline()](en/reference/image/figures/imagedashedline.png)

</div>

<div class="example">

<div class="title">

Alternative to `imagedashedline`

</div>

```
<?php
// Create a 100x100 image
$im = imagecreatetruecolor(100, 100);
$white = imagecolorallocate($im, 0xFF, 0xFF, 0xFF);

// Define our style: First 4 pixels is white and the 
// next 4 is transparent. This creates the dashed line effect
$style = Array(
                $white, 
                $white, 
                $white, 
                $white, 
                IMG_COLOR_TRANSPARENT, 
                IMG_COLOR_TRANSPARENT, 
                IMG_COLOR_TRANSPARENT, 
                IMG_COLOR_TRANSPARENT
                );

imagesetstyle($im, $style);

// Draw the dashed line
imageline($im, 50, 25, 50, 75, IMG_COLOR_STYLED);

// Save the image
imagepng($im, './imageline.png');
?>

    
```

</div>

# See Also

imagesetstyle

imageline
