<!-- Source: PHP Documentation, php/doc-en, reference/image/functions/imagecolorresolvealpha.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

imagecolorresolvealpha

Get the index of the specified color + alpha or its closest possible alternative

# Description

    int imagecolorresolvealpha(GdImage $image, int $red, int $green, int $blue, int $alpha)

This function is guaranteed to return a color index for a requested color, either the exact color or the closest possible alternative.

# Parameters

`red`  

`green`  

`blue`  

`alpha`  
A value between `0` and `127`. `0` indicates completely opaque while `127` indicates completely transparent.

The colors parameters are integers between 0 and 255 or hexadecimals between 0x00 and 0xFF.

# Return Values

Returns a color index.

# Changelog

| Version | Description |
|---------|-------------|

# Examples

<div class="example">

<div class="title">

Using `imagecoloresolvealpha` to get colors from an image

</div>

```
<?php
// Load an image
$im = imagecreatefromgif('phplogo.gif');

// Get closest colors from the image
$colors = array();
$colors[] = imagecolorresolvealpha($im, 255, 255, 255, 0);
$colors[] = imagecolorresolvealpha($im, 0, 0, 200, 127);

// Output
print_r($colors);
?>
  
   
```

    Array
    (
        [0] => 89
        [1] => 85
    )

       

</div>

# See Also

imagecolorclosestalpha
