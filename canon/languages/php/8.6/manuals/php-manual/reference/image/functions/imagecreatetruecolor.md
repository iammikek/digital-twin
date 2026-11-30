<!-- Source: PHP Documentation, php/doc-en, reference/image/functions/imagecreatetruecolor.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

imagecreatetruecolor

Create a new true color image

# Description

    GdImage imagecreatetruecolor(int $width, int $height)

`imagecreatetruecolor` returns an image object representing a black image of the specified size.

# Parameters

`width`  
Image width.

`height`  
Image height.

# Return Values

# Changelog

| Version | Description |
|----|----|
| 8.0.0 | On success, this function returns a `GDImage` instance now; previously, a `resource` was returned. |

# Examples

<div class="example">

<div class="title">

Creating a new GD image stream and outputting an image.

</div>

```
<?php
header ('Content-Type: image/png');
$im = @imagecreatetruecolor(120, 20)
      or die('Cannot Initialize new GD image stream');
$text_color = imagecolorallocate($im, 233, 14, 91);
imagestring($im, 1, 5, 5,  'A Simple Text String', $text_color);
imagepng($im);
?>

    
```

![Output of example : Creating a new GD image stream and outputting an image.](en/reference/image/figures/imagecreatetruecolor.png)

</div>

# See Also

imagecreate
