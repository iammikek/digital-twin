<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagick/rotateimage.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Imagick::rotateImage

Rotates an image

# Description

    bool Imagick::rotateImage(mixed $background, float $degrees)

Rotates an image the specified number of degrees. Empty triangles left over from rotating the image are filled with the background color.

# Parameters

`background`  
The background color

`degrees`  
Rotation angle, in degrees. The rotation angle is interpreted as the number of degrees to rotate the image clockwise.

# Return Values

# Changelog

| Version | Description |
|----|----|
| PECL imagick 2.1.0 | Now allows a string representing the color as the first parameter. Previous versions allow only an ImagickPixel object. |

# Examples

<div class="example">

<div class="title">

`Imagick::rotateImage`

</div>

```
      
<?php
function rotateImage($imagePath, $angle, $color) {
    $imagick = new \Imagick(realpath($imagePath));
    $imagick->rotateimage($color, $angle);
    header("Content-Type: image/jpg");
    echo $imagick->getImageBlob();
}

?>

      
```

</div>
