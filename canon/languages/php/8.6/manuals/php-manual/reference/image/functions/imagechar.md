<!-- Source: PHP Documentation, php/doc-en, reference/image/functions/imagechar.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

imagechar

Draw a character horizontally

# Description

    true imagechar(GdImage $image, GdFont $font, int $x, int $y, string $char, int $color)

`imagechar` draws the first character of `char` in the image identified by `image` with its upper-left at `x`,`y` (top left is 0, 0) with the color `color`.

# Parameters

`x`  
x-coordinate of the start.

`y`  
y-coordinate of the start.

`char`  
The character to draw.

`color`  

# Return Values

# Changelog

| Version | Description |
|---------|-------------|

# Examples

<div class="example">

<div class="title">

`imagechar` example

</div>

```
<?php

$im = imagecreate(100, 100);

$string = 'PHP';

$bg = imagecolorallocate($im, 255, 255, 255);
$black = imagecolorallocate($im, 0, 0, 0);

// prints a black "P" in the top left corner
imagechar($im, 1, 0, 0, $string, $black);

header('Content-type: image/png');
imagepng($im);

?>

    
```

![Output of example : imagechar()](en/reference/image/figures/imagechar.png)

</div>

# See Also

imagecharup

imageloadfont
