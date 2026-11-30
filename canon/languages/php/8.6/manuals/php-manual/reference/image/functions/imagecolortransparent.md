<!-- Source: PHP Documentation, php/doc-en, reference/image/functions/imagecolortransparent.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

imagecolortransparent

Define a color as transparent

# Description

    int imagecolortransparent(GdImage $image, [int $color = null])

Gets or sets the transparent color in the given `image`.

# Parameters

`color`  

# Return Values

The identifier of the new (or current, if none is specified) transparent color is returned. If `color` is `null`, and the image has no transparent color, the returned identifier will be `-1`.

# Changelog

| Version | Description              |
|---------|--------------------------|
| 8.0.0   | `color` is now nullable. |

# Examples

<div class="example">

<div class="title">

`imagecolortransparent` example

</div>

```
<?php
// Create a 55x30 image
$im = imagecreatetruecolor(55, 30);
$red = imagecolorallocate($im, 255, 0, 0);
$black = imagecolorallocate($im, 0, 0, 0);

// Make the background transparent
imagecolortransparent($im, $black);

// Draw a red rectangle
imagefilledrectangle($im, 4, 4, 50, 25, $red);

// Save the image
imagepng($im, './imagecolortransparent.png');
?>

    
```

![Output of example : imagecolortransparent()](en/reference/image/figures/imagecolortransparent.png)

</div>

# Notes

> [!NOTE]
> Transparency is copied only with `imagecopymerge` and true color images, not with `imagecopy` or palette images.

> [!NOTE]
> The transparent color is a property of the image, transparency is not a property of the color. Once you have set a color to be the transparent color, any regions of the image in that color that were drawn previously will be transparent.
