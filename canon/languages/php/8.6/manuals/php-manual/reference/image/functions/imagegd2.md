<!-- Source: PHP Documentation, php/doc-en, reference/image/functions/imagegd2.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

imagegd2

Output GD2 image to browser or file

# Description

    bool imagegd2(GdImage $image, [string $file = null], [int $chunk_size = 128], [int $mode = IMG_GD2_RAW])

Outputs or saves the given `image` in GD2 format.

# Parameters

`file`  

`chunk_size`  
Chunk size.

`mode`  
Either `IMG_GD2_RAW` or `IMG_GD2_COMPRESSED`. Default is `IMG_GD2_RAW`.

# Return Values

# Changelog

| Version | Description             |
|---------|-------------------------|
| 8.0.3   | `file` is now nullable. |

# Examples

<div class="example">

<div class="title">

Outputting a GD2 image

</div>

```
<?php
// Create a blank image and add some text
$im = imagecreatetruecolor(120, 20);
$text_color = imagecolorallocate($im, 233, 14, 91);
imagestring($im, 1, 5, 5,  "A Simple Text String", $text_color);

// Output the image
imagegd2($im);
?>

    
```

</div>

<div class="example">

<div class="title">

Saving a GD2 image

</div>

```
<?php
// Create a blank image and add some text
$im = imagecreatetruecolor(120, 20);
$text_color = imagecolorallocate($im, 233, 14, 91);
imagestring($im, 1, 5, 5,  "A Simple Text String", $text_color);

// Save the gd2 image
// The file format for GD2 images is .gd2, see https://libgd.github.io/manuals/2.3.3/files/gd_gd-c.html
imagegd2($im, 'simple.gd2');
?>

    
```

</div>

# Notes

> [!NOTE]
> The GD2 format is commonly used to allow fast loading of parts of images. Note that the GD2 format is only usable in GD2-compatible applications.

# See Also

imagegd
