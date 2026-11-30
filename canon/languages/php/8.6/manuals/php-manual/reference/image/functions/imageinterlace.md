<!-- Source: PHP Documentation, php/doc-en, reference/image/functions/imageinterlace.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

imageinterlace

Enable or disable interlace

# Description

    bool imageinterlace(GdImage $image, [bool $enable = null])

`imageinterlace` turns the interlace bit on or off.

If the interlace bit is set and the image is used as a JPEG image, the image is created as a progressive JPEG.

# Parameters

`enable`  
If `true`, the image will be interlaced, if `false` the interlace bit is turned off. Passing `null` will result in the interlacing behavior not being changed.

# Return Values

Returns `true` if the interlace bit is set for the image, `false` otherwise.

# Changelog

| Version | Description |
|----|----|
| 8.0.5 | `imageinterlace` returns a `bool` now; previously it returned an `int` (non-zero for interlaced images, zero otherwise). |
| 8.0.0 | `enable` expects a `bool` now; previously it expected an `int`. |

# Examples

<div class="example">

<div class="title">

Turn on interlacing using `imageinterlace`

</div>

```
<?php
// Create an image instance
$im = imagecreatefromgif('php.gif');

// Enable interlancing
imageinterlace($im, true);

// Save the interlaced image
imagegif($im, './php_interlaced.gif');
?>

    
```

</div>
