<!-- Source: PHP Documentation, php/doc-en, reference/image/functions/imagecreatefromgd2.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

imagecreatefromgd2

Create a new image from GD2 file or URL

# Description

    GdImage imagecreatefromgd2(string $filename)

Create a new image from GD2 file or URL.

# Parameters

`filename`  
Path to the GD2 image.

# Return Values

# Changelog

| Version | Description |
|----|----|
| 8.0.0 | On success, this function returns a `GDImage` instance now; previously, a `resource` was returned. |

# Examples

<div class="example">

<div class="title">

`imagecreatefromgd2` example

</div>

```
<?php
// Load the gd2 image
$im = imagecreatefromgd2('./test.gd2');

// Apply an effect on the image, in this 
// case negate the image
if(function_exists('imagefilter'))
{
    imagefilter($im, IMG_FILTER_NEGATE);
}

// Save the image
imagegd2($im, './test_updated.gd2');
?>

    
```

</div>

# Notes
