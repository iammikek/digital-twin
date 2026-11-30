<!-- Source: PHP Documentation, php/doc-en, reference/image/functions/imagestringup.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

imagestringup

Draw a string vertically

# Description

    true imagestringup(GdImage $image, GdFont $font, int $x, int $y, string $string, int $color)

Draws a `string` vertically at the given coordinates.

# Parameters

`x`  
x-coordinate of the bottom left corner.

`y`  
y-coordinate of the bottom left corner.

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

`imagestringup` example

</div>

```
<?php
// create a 100*100 image
$im = imagecreatetruecolor(100, 100);

// Write the text
$textcolor = imagecolorallocate($im, 0xFF, 0xFF, 0xFF);
imagestringup($im, 3, 40, 80, 'gd library', $textcolor);

// Save the image
imagepng($im, './stringup.png');
?>

    
```

![Output of example : imagestringup()](en/reference/image/figures/imagestringup.png)

</div>

# See Also

imagestring

imageloadfont
