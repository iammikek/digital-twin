<!-- Source: PHP Documentation, php/doc-en, reference/image/functions/imagewbmp.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

imagewbmp

# Description

    bool imagewbmp(GdImage $image, [resource $file = null], [int $foreground_color = null])

`imagewbmp` outputs or save a WBMP version of the given `image`.

# Parameters

`file`  

`foreground_color`  
You can set the foreground color with this parameter by setting an identifier obtained from `imagecolorallocate`. The default foreground color is black.

# Return Values

# Changelog

| Version | Description                         |
|---------|-------------------------------------|
| 8.0.0   | `foreground_color` is nullable now. |

# Examples

<div class="example">

<div class="title">

Outputting a WBMP image

</div>

```
<?php
// Create a blank image and add some text
$im = imagecreatetruecolor(120, 20);
$text_color = imagecolorallocate($im, 233, 14, 91);
imagestring($im, 1, 5, 5,  'A Simple Text String', $text_color);

// Set the content type header - in this case image/vnd.wap.wbmp
// Hint: see image_type_to_mime_type() for content-types
header('Content-Type: image/vnd.wap.wbmp');

// Output the image
imagewbmp($im);
?>

    
```

</div>

<div class="example">

<div class="title">

Saving the WBMP image

</div>

```
<?php
// Create a blank image and add some text
$im = imagecreatetruecolor(120, 20);
$text_color = imagecolorallocate($im, 233, 14, 91);
imagestring($im, 1, 5, 5,  'A Simple Text String', $text_color);

// Save the image
imagewbmp($im, 'simpletext.wbmp');
?>

    
```

</div>

<div class="example">

<div class="title">

Outputting the image with a different foreground

</div>

```
<?php
// Create a blank image and add some text
$im = imagecreatetruecolor(120, 20);
$text_color = imagecolorallocate($im, 233, 14, 91);
imagestring($im, 1, 5, 5,  'A Simple Text String', $text_color);

// Set the content type header - in this case image/vnd.wap.wbmp
// Hint: see image_type_to_mime_type() for content-types
header('Content-Type: image/vnd.wap.wbmp');

// Set a replacement foreground color
$foreground_color = imagecolorallocate($im, 255, 0, 0);

imagewbmp($im, NULL, $foreground_color);
?>

    
```

</div>

# See Also

image2wbmp

imagepng

imagegif

imagejpeg

imagetypes
