<!-- Source: PHP Documentation, php/doc-en, reference/image/functions/imagejpeg.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

imagejpeg

# Description

    bool imagejpeg(GdImage $image, [resource $file = null], [int $quality = -1])

`imagejpeg` creates a JPEG file from the given `image`.

# Parameters

`file`  

`quality`  
`quality` is optional, and ranges from 0 (worst quality, smaller file) to 100 (best quality, biggest file). The default (`-1`) uses the default IJG quality value (about 75).

# Return Values

# Errors/Exceptions

Throws a `ValueError` if `quality` is invalid.

# Changelog

| Version | Description                                        |
|---------|----------------------------------------------------|
| 8.4.0   | Now throws a `ValueError` if `quality` is invalid. |

# Examples

<div class="example">

<div class="title">

Outputting a JPEG image to the browser

</div>

```
<?php
// Create a blank image and add some text
$im = imagecreatetruecolor(120, 20);
$text_color = imagecolorallocate($im, 233, 14, 91);
imagestring($im, 1, 5, 5,  'A Simple Text String', $text_color);

// Set the content type header - in this case image/jpeg
header('Content-Type: image/jpeg');

// Output the image
imagejpeg($im);
?>

    
```

![Output of example : Outputting a JPEG image](en/reference/image/figures/imagejpeg.jpg)

</div>

<div class="example">

<div class="title">

Saving a JPEG image to a file

</div>

```
<?php
// Create a blank image and add some text
$im = imagecreatetruecolor(120, 20);
$text_color = imagecolorallocate($im, 233, 14, 91);
imagestring($im, 1, 5, 5,  'A Simple Text String', $text_color);

// Save the image as 'simpletext.jpg'
imagejpeg($im, 'simpletext.jpg');
?>

    
```

</div>

<div class="example">

<div class="title">

Outputting the image at 75% quality to the browser

</div>

```
<?php
// Create a blank image and add some text
$im = imagecreatetruecolor(120, 20);
$text_color = imagecolorallocate($im, 233, 14, 91);
imagestring($im, 1, 5, 5,  'A Simple Text String', $text_color);

// Set the content type header - in this case image/jpeg
header('Content-Type: image/jpeg');

// Skip the file parameter using NULL, then set the quality to 75%
imagejpeg($im, NULL, 75);
?>

    
```

</div>

# Notes

> [!NOTE]
> If you want to output Progressive JPEGs, you need to set interlacing on with `imageinterlace`.

# See Also

imagepng

imagegif

imagewbmp

imageinterlace

imagetypes
