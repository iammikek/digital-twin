<!-- Source: PHP Documentation, php/doc-en, reference/image/functions/imagebmp.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

imagebmp

Output a BMP image to browser or file

# Description

    bool imagebmp(GdImage $image, [resource $file = null], [bool $compressed = true])

Outputs or saves a BMP version of the given `image`.

The bit depth of the BMP is chosen from the `image`; it cannot be specified:

- A truecolor image is saved with 32 bits per pixel, including its alpha channel, if at least one of its pixels is not fully opaque, and with 24 bits per pixel otherwise.

- A palette image is saved with 1 bit per pixel if its palette has at most 2 colors, with 4 bits per pixel if it has at most 16 colors, and with 8 bits per pixel otherwise. The number of colors in the palette is the one returned by `imagecolorstotal`.

> [!NOTE]
> This applies to the bundled GD library as of PHP 8.6.0. Older versions of the GD library, including the bundled one prior to PHP 8.6.0, save truecolor images with 24 bits per pixel, without their alpha channel, and palette images with 8 bits per pixel.

# Parameters

`file`  
> [!NOTE]
> `null` is invalid if the `compressed` arguments is not used.

`compressed`  
Whether the BMP should be compressed with run-length encoding (RLE), or not.

Only BMPs with 4 or 8 bits per pixel can be compressed; for other bit depths, this parameter is ignored.

# Return Values

# Changelog

| Version | Description |
|----|----|
| 8.6.0 | The bundled GD library now saves truecolor images that are not fully opaque with 32 bits per pixel, and palette images with 1, 4, or 8 bits per pixel, depending on the number of colors in their palette. Previously, truecolor images were always saved with 24 bits per pixel, and palette images with 8 bits per pixel. |
| 8.0.0 | The type of `compressed` is `bool` now; formerly it was `int`. |

# Examples

<div class="example">

<div class="title">

Saving a BMP file

</div>

```
<?php
// Create a blank image and add some text
$im = imagecreatetruecolor(120, 20);
$text_color = imagecolorallocate($im, 233, 14, 91);

imagestring($im, 1, 5, 5,  'BMP with PHP', $text_color);

// Save the image
imagebmp($im, 'php.bmp');
?>

    
```

</div>

<div class="example">

<div class="title">

Saving a 1-bit BMP

</div>

As of PHP 8.6.0, with the bundled GD library, an image converted to a palette with 2 colors is saved with 1 bit per pixel, as expected by devices such as thermal printers.

```
<?php
$im = imagecreatetruecolor(120, 40);
imagefill($im, 0, 0, imagecolorallocate($im, 255, 255, 255));
imagestring($im, 5, 10, 12, 'Total: 9.99', imagecolorallocate($im, 0, 0, 0));

// Reduce the image to 2 colors, using dithering
imagetruecolortopalette($im, true, 2);

imagebmp($im, 'receipt.bmp');
?>

   
```

</div>
