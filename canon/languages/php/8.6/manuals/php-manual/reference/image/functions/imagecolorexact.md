<!-- Source: PHP Documentation, php/doc-en, reference/image/functions/imagecolorexact.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

imagecolorexact

Get the index of the specified color

# Description

    int imagecolorexact(GdImage $image, int $red, int $green, int $blue)

Returns the index of the specified color in the palette of the image.

# Parameters

`red`  

`green`  

`blue`  

# Return Values

Returns the index of the specified color in the palette, or -1 if the color does not exist.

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
$colors[] = imagecolorexact($im, 255, 0, 0);
$colors[] = imagecolorexact($im, 0, 0, 0);
$colors[] = imagecolorexact($im, 255, 255, 255);
$colors[] = imagecolorexact($im, 100, 255, 52);

print_r($colors);
?>

   
```

    Array
    (
        [0] => 16711680
        [1] => 0
        [2] => 16777215
        [3] => 6618932
    )

       

</div>

# See Also

imagecolorclosest
