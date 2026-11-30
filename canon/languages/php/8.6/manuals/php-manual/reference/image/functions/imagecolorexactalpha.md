<!-- Source: PHP Documentation, php/doc-en, reference/image/functions/imagecolorexactalpha.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

imagecolorexactalpha

Get the index of the specified color + alpha

# Description

    int imagecolorexactalpha(GdImage $image, int $red, int $green, int $blue, int $alpha)

Returns the index of the specified color+alpha in the palette of the image.

# Parameters

`red`  

`green`  

`blue`  

`alpha`  
A value between `0` and `127`. `0` indicates completely opaque while `127` indicates completely transparent.

The colors parameters are integers between 0 and 255 or hexadecimals between 0x00 and 0xFF.

# Return Values

Returns the index of the specified color+alpha in the palette of the image, or -1 if the color does not exist in the image's palette.

# Changelog

| Version | Description |
|---------|-------------|

# Examples

<div class="example">

<div class="title">

Get colors from the GD logo

</div>

```
<?php

// Setup an image
$im = imagecreatefrompng('./gdlogo.png');

$colors   = Array();
$colors[] = imagecolorexactalpha($im, 255, 0, 0, 0);
$colors[] = imagecolorexactalpha($im, 0, 0, 0, 127);
$colors[] = imagecolorexactalpha($im, 255, 255, 255, 55);
$colors[] = imagecolorexactalpha($im, 100, 255, 52, 20);

print_r($colors);
?>

   
```

    Array
    (
        [0] => 16711680
        [1] => 2130706432
        [2] => 939524095
        [3] => 342163252
    )

       

</div>

# See Also

imagecolorclosestalpha
