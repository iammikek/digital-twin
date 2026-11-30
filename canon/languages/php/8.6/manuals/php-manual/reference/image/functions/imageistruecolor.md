<!-- Source: PHP Documentation, php/doc-en, reference/image/functions/imageistruecolor.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

imageistruecolor

Finds whether an image is a truecolor image

# Description

    bool imageistruecolor(GdImage $image)

`imageistruecolor` finds whether the image `image` is a truecolor image.

# Parameters

# Return Values

Returns `true` if the `image` is truecolor, `false` otherwise.

# Changelog

| Version | Description |
|---------|-------------|

# Examples

<div class="example">

<div class="title">

Simple detection of true color image instances using `imageistruecolor`

</div>

```
<?php
// $im is an image instance

// Check if image is a true color image or not
if(!imageistruecolor($im))
{
    // Create a new true color image instance
    $tc = imagecreatetruecolor(imagesx($im), imagesy($im));

    // Copy over the pixels
    imagecopy($tc, $im, 0, 0, 0, 0, imagesx($im), imagesy($im));

    $im = $tc;
    $tc = NULL;

    // OR use imagepalettetotruecolor()
}

// Continue working with image instance
?>

    
```

</div>

# See Also

imagecreatetruecolor

imagepalettetotruecolor
