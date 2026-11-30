<!-- Source: PHP Documentation, php/doc-en, reference/image/functions/imagegd.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

imagegd

Output GD image to browser or file

# Description

    bool imagegd(GdImage $image, [string $file = null])

Outputs or saves the given `image` in GD format.

# Parameters

`file`  

# Return Values

# Changelog

| Version | Description |
|----|----|
| 8.0.3 | `file` is now nullable. |
| 7.2.0 | `imagegd` now allows to output truecolor images. Formerly, these have been implicitly converted to palette. |

# Examples

<div class="example">

<div class="title">

Outputting a GD image

</div>

```
<?php
// Create a blank image and add some text
$im = imagecreatetruecolor(120, 20);
$text_color = imagecolorallocate($im, 233, 14, 91);
imagestring($im, 1, 5, 5,  "A Simple Text String", $text_color);

// Output the image
imagegd($im);
?>

    
```

</div>

<div class="example">

<div class="title">

Saving a GD image

</div>

```
<?php
// Create a blank image and add some text
$im = imagecreatetruecolor(120, 20);
$text_color = imagecolorallocate($im, 233, 14, 91);
imagestring($im, 1, 5, 5,  "A Simple Text String", $text_color);

// Save the gd image
// The file format for GD images is .gd, see https://libgd.github.io/manuals/2.3.3/files/gd_gd-c.html
imagegd($im, 'simple.gd');
?>

    
```

</div>

# Notes

> [!NOTE]
> The GD format is commonly used to allow fast loading of parts of images. Note that the GD format is only usable in GD-compatible applications.

# See Also

imagegd2
