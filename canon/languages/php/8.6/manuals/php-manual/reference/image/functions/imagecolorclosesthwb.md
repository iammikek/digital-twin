<!-- Source: PHP Documentation, php/doc-en, reference/image/functions/imagecolorclosesthwb.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

imagecolorclosesthwb

Get the index of the color which has the hue, white and blackness

# Description

    int imagecolorclosesthwb(GdImage $image, int $red, int $green, int $blue)

Get the index of the color which has the hue, white and blackness nearest the given color.

# Parameters

`red`  

`green`  

`blue`  

# Return Values

Returns an integer with the index of the color which has the hue, white and blackness nearest the given color.

# Changelog

| Version | Description |
|---------|-------------|

# Examples

<div class="example">

<div class="title">

Example of using `imagecolorclosesthwb`

</div>

```
<?php
$im = imagecreatefromgif('php.gif');

echo 'HWB: ' . imagecolorclosesthwb($im, 116, 115, 152);
?>

    
```

    HWB: 33

        

</div>

# See Also

imagecolorclosest
