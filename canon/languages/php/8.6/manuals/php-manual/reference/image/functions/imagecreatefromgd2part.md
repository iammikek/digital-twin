<!-- Source: PHP Documentation, php/doc-en, reference/image/functions/imagecreatefromgd2part.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

imagecreatefromgd2part

Create a new image from a given part of GD2 file or URL

# Description

    GdImage imagecreatefromgd2part(string $filename, int $x, int $y, int $width, int $height)

Create a new image from a given part of GD2 file or URL.

# Parameters

`filename`  
Path to the GD2 image.

`x`  
x-coordinate of source point.

`y`  
y-coordinate of source point.

`width`  

`height`  

# Return Values

# Changelog

| Version | Description |
|----|----|
| 8.0.0 | On success, this function returns a `GDImage` instance now; previously, a `resource` was returned. |

# Examples

<div class="example">

<div class="title">

`imagecreatefromgd2part` example

</div>

```
<?php
// For this example we need the image size before
$image = getimagesize('./test.gd2');

// Create the image instance now we got the image 
// sizes
$im = imagecreatefromgd2part('./test.gd2', 4, 4, ($image[0] / 2) - 6, ($image[1] / 2) - 6);

// Do an image operation, in this case we emboss the image
if(function_exists('imagefilter'))
{
    imagefilter($im, IMG_FILTER_EMBOSS);
}

// Save optimized image
imagegd2($im, './test_emboss.gd2');
?>

    
```

</div>

# Notes
