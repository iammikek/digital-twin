<!-- Source: PHP Documentation, php/doc-en, reference/image/functions/imagefill.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

imagefill

Flood fill

# Description

    true imagefill(GdImage $image, int $x, int $y, int $color)

Performs a flood fill starting at the given coordinate (top left is 0, 0) with the given `color` in the `image`.

# Parameters

`x`  
x-coordinate of start point.

`y`  
y-coordinate of start point.

`color`  
The fill color.

# Return Values

# Changelog

| Version | Description |
|---------|-------------|

# Examples

<div class="example">

<div class="title">

`imagefill` example

</div>

```
<?php

$im = imagecreatetruecolor(100, 100);

// sets background to red
$red = imagecolorallocate($im, 255, 0, 0);
imagefill($im, 0, 0, $red);

header('Content-type: image/png');
imagepng($im);
?>

    
```

![Output of example : imagefill()](en/reference/image/figures/imagefill.png)

</div>

# See Also

imagecolorallocate
