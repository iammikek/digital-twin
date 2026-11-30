<!-- Source: PHP Documentation, php/doc-en, reference/image/functions/imagecharup.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

imagecharup

Draw a character vertically

# Description

    true imagecharup(GdImage $image, GdFont $font, int $x, int $y, string $char, int $color)

Draws the character `char` vertically at the specified coordinate on the given `image`.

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

`imagecharup` example

</div>

```
<?php

$im = imagecreate(100, 100);

$string = 'Note that the first letter is a N';

$bg = imagecolorallocate($im, 255, 255, 255);
$black = imagecolorallocate($im, 0, 0, 0);

// prints a black "Z" on a white background
imagecharup($im, 3, 10, 10, $string, $black);

header('Content-type: image/png');
imagepng($im);

?>

    
```

![Output of example : imagecharup()](en/reference/image/figures/imagecharup.png)

</div>

# See Also

imagechar

imageloadfont
