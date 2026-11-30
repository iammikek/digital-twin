<!-- Source: PHP Documentation, php/doc-en, reference/image/functions/imagedestroy.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

imagedestroy

Destroy an image

# Description

    true imagedestroy(GdImage $image)

Prior to PHP 8.0.0, `imagedestroy` freed any memory associated with the `image` resource. As of 8.0.0, the GD extension uses objects instead of resources, and objects cannot be explicitly closed.

# Parameters

# Return Values

# Changelog

| Version | Description                        |
|---------|------------------------------------|
| 8.5.0   | This function has been deprecated. |
| 8.0.0   | This function is a NOP now.        |

# Examples

<div class="example">

<div class="title">

Using `imagedestroy` prior to PHP 8.0.0

</div>

```
<?php
// create a 100 x 100 image
$im = imagecreatetruecolor(100, 100);

// alter or save the image

// frees image from memory
imagedestroy($im);
?>

    
```

</div>
