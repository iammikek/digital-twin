<!-- Source: PHP Documentation, php/doc-en, reference/image/functions/imagesetstyle.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

imagesetstyle

Set the style for line drawing

# Description

    bool imagesetstyle(GdImage $image, array $style)

`imagesetstyle` sets the style to be used by all line drawing functions (such as `imageline` and `imagepolygon`) when drawing with the special color `IMG_COLOR_STYLED` or lines of images with color `IMG_COLOR_STYLEDBRUSHED`.

# Parameters

`style`  
An array of pixel colors. You can use the `IMG_COLOR_TRANSPARENT` constant to add a transparent pixel. Note that `style` must not be an empty `array`.

# Return Values

# Examples

Following example script draws a dashed line from upper left to lower right corner of the canvas:

<div class="example">

<div class="title">

`imagesetstyle` example

</div>

```
<?php
header("Content-type: image/jpeg");
$im  = imagecreatetruecolor(100, 100);
$w   = imagecolorallocate($im, 255, 255, 255);
$red = imagecolorallocate($im, 255, 0, 0);

/* Draw a dashed line, 5 red pixels, 5 white pixels */
$style = array($red, $red, $red, $red, $red, $w, $w, $w, $w, $w);
imagesetstyle($im, $style);
imageline($im, 0, 0, 100, 100, IMG_COLOR_STYLED);

/* Draw a line of happy faces using imagesetbrush() with imagesetstyle */
$style = array($w, $w, $w, $w, $w, $w, $w, $w, $w, $w, $w, $w, $red);
imagesetstyle($im, $style);

$brush = imagecreatefrompng("http://www.libpng.org/pub/png/images/smile.happy.png");
$w2 = imagecolorallocate($brush, 255, 255, 255);
imagecolortransparent($brush, $w2);
imagesetbrush($im, $brush);
imageline($im, 100, 0, 0, 100, IMG_COLOR_STYLEDBRUSHED);

imagejpeg($im);
?>

    
```

![Output of example : imagesetstyle()](en/reference/image/figures/imagesetstyle.jpg)

</div>

# See Also

imagesetbrush

imageline
