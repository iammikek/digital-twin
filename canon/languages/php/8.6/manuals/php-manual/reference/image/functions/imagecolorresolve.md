<!-- Source: PHP Documentation, php/doc-en, reference/image/functions/imagecolorresolve.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

imagecolorresolve

Get the index of the specified color or its closest possible alternative

# Description

    int imagecolorresolve(GdImage $image, int $red, int $green, int $blue)

This function is guaranteed to return a color index for a requested color, either the exact color or the closest possible alternative.

# Parameters

`red`  

`green`  

`blue`  

# Return Values

Returns a color index.

# Changelog

| Version | Description |
|---------|-------------|

# Examples

<div class="example">

<div class="title">

Using `imagecoloresolve` to get colors from an image

</div>

```
<?php
// Load an image
$im = imagecreatefromgif('phplogo.gif');

// Get closest colors from the image
$colors = array();
$colors[] = imagecolorresolve($im, 255, 255, 255);
$colors[] = imagecolorresolve($im, 0, 0, 200);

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

imagecolorclosest
