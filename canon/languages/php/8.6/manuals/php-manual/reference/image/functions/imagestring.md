<!-- Source: PHP Documentation, php/doc-en, reference/image/functions/imagestring.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

imagestring

Draw a string horizontally

# Description

    true imagestring(GdImage $image, GdFont $font, int $x, int $y, string $string, int $color)

Draws a `string` at the given coordinates.

# Parameters

`x`  
x-coordinate of the upper left corner.

`y`  
y-coordinate of the upper left corner.

`string`  
The string to be written.

`color`  

# Return Values

# Changelog

| Version | Description |
|---------|-------------|

# Examples

<div class="example">

<div class="title">

`imagestring` example

</div>

```
<?php
// Create a 100*30 image
$im = imagecreate(100, 30);

// White background and blue text
$bg = imagecolorallocate($im, 255, 255, 255);
$textcolor = imagecolorallocate($im, 0, 0, 255);

// Write the string at the top left
imagestring($im, 5, 0, 0, 'Hello world!', $textcolor);

// Output the image
header('Content-type: image/png');

imagepng($im);
?>

    
```

![Output of example : imagestring()](en/reference/image/figures/imagestring.png)

</div>

# See Also

imagestringup

imageloadfont

imagettftext
