<!-- Source: PHP Documentation, php/doc-en, reference/image/functions/imagefilledellipse.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

imagefilledellipse

Draw a filled ellipse

# Description

    true imagefilledellipse(GdImage $image, int $center_x, int $center_y, int $width, int $height, int $color)

Draws an ellipse centered at the specified coordinate on the given `image`.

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
The fill color.

# Return Values

# Changelog

| Version | Description |
|---------|-------------|

# Examples

<div class="example">

<div class="title">

`imagefilledellipse` example

</div>

```
<?php

// create a blank image
$image = imagecreatetruecolor(400, 300);

// fill the background color
$bg = imagecolorallocate($image, 0, 0, 0);

// choose a color for the ellipse
$col_ellipse = imagecolorallocate($image, 255, 255, 255);

// draw the white ellipse
imagefilledellipse($image, 200, 150, 300, 200, $col_ellipse);

// output the picture
header("Content-type: image/png");
imagepng($image);

?>

    
```

![Output of example : imagefilledellipse()](en/reference/image/figures/imagefilledellipse.png)

</div>

# Notes

> [!NOTE]
> `imagefilledellipse` ignores `imagesetthickness`.

# See Also

imageellipse

imagefilledarc
