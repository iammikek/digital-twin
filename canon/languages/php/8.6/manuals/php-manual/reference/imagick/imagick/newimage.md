<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagick/newimage.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Imagick::newImage

Creates a new image

# Description

    bool Imagick::newImage(int $cols, int $rows, mixed $background, [string $format])

Creates a new image and associates ImagickPixel value as background color

# Parameters

`cols`  
Columns in the new image

`rows`  
Rows in the new image

`background`  
The background color used for this image

`format`  
Image format. This parameter was added in Imagick version 2.0.1.

# Return Values

# Errors/Exceptions

# Changelog

| Version | Description |
|----|----|
| PECL imagick 2.1.0 | Now allows a string representing the color as the third parameter. Previous versions allow only an ImagickPixel object. |

# Examples

<div class="example">

<div class="title">

Using `Imagick::newImage`:

</div>

Create a new image and display it.

```
<?php

$image = new Imagick();
$image->newImage(100, 100, new ImagickPixel('red'));
$image->setImageFormat('png');

header('Content-type: image/png');
echo $image;

?>

    
```

</div>
