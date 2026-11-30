<!-- Source: PHP Documentation, php/doc-en, reference/image/functions/imagecolorsforindex.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

imagecolorsforindex

Get the colors for an index

# Description

    array imagecolorsforindex(GdImage $image, int $color)

Gets the color for a specified index.

# Parameters

`color`  
The color index.

# Return Values

Returns an associative array with red, green, blue and alpha keys that contain the appropriate values for the specified color index.

# Changelog

| Version | Description |
|----|----|
| 8.0.0 | `imagecolorsforindex` now throws a `ValueError` exception if `color` is out of range; previously, `false` was returned instead. |

# Examples

<div class="example">

<div class="title">

`imagecolorsforindex` example

</div>

```
<?php

// open an image
$im = imagecreatefrompng('nexen.png');

// get a color
$start_x = 40;
$start_y = 50;
$color_index = imagecolorat($im, $start_x, $start_y);

// make it human readable
$color_tran = imagecolorsforindex($im, $color_index);

// what is it ?
print_r($color_tran);

?>

    
```

    Array
    (
       [red] => 226
       [green] => 222
       [blue] => 252
       [alpha] => 0
    )

        

</div>

# See Also

imagecolorat

imagecolorexact
