<!-- Source: PHP Documentation, php/doc-en, reference/image/functions/imageellipse.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

imageellipse

Draw an ellipse

# Description

    true imageellipse(GdImage $image, int $center_x, int $center_y, int $width, int $height, int $color)

Draws an ellipse centered at the specified coordinates.

# Parameters

`center_x`  
x-coordinate of the center.

`center_y`  
y-coordinate of the center.

`width`  
The ellipse width.

`height`  
The ellipse height.

`color`  
The color of the ellipse.

# Return Values

# Changelog

| Version | Description |
|---------|-------------|

# Examples

<div class="example">

<div class="title">

`imageellipse` example

</div>

```
<?php

// Create a blank image.
$image = imagecreatetruecolor(400, 300);

// Select the background color.
$bg = imagecolorallocate($image, 0, 0, 0);

// Fill the background with the color selected above.
imagefill($image, 0, 0, $bg);

// Choose a color for the ellipse.
$col_ellipse = imagecolorallocate($image, 255, 255, 255);

// Draw the ellipse.
imageellipse($image, 200, 150, 300, 200, $col_ellipse);

// Output the image.
header("Content-type: image/png");
imagepng($image);

?>

    
```

![Output of example : imageellipse()](en/reference/image/figures/imageellipse.png)

</div>

# Notes

> [!NOTE]
> `imageellipse` ignores `imagesetthickness`.

# See Also

imagefilledellipse

imagearc
