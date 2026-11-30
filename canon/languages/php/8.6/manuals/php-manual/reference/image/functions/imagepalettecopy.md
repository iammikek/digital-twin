<!-- Source: PHP Documentation, php/doc-en, reference/image/functions/imagepalettecopy.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

imagepalettecopy

Copy the palette from one image to another

# Description

    void imagepalettecopy(GdImage $dst, GdImage $src)

`imagepalettecopy` copies the palette from the `src` image to the `dst` image.

# Parameters

`dst`  
The destination image object.

`src`  
The source image object.

# Return Values

# Changelog

| Version | Description |
|----|----|
| 8.0.0 | `dst` and `src` expect `GdImage` instances now; previously, `resource`s were expected. |

# Examples

<div class="example">

<div class="title">

`imagepalettecopy` example

</div>

```
<?php
// Create two palette images
$palette1 = imagecreate(100, 100);
$palette2 = imagecreate(100, 100);

// Allocate the background to be 
// green in the first palette image
$green = imagecolorallocate($palette1, 0, 255, 0);

// Copy the palette from image 1 to image 2
imagepalettecopy($palette2, $palette1);

// Since the palette is now copied we can use the 
// green color allocated to image 1 without using 
// imagecolorallocate() twice
imagefilledrectangle($palette2, 0, 0, 99, 99, $green);

// Output image to the browser
header('Content-type: image/png');

imagepng($palette2);
?>

    
```

</div>
