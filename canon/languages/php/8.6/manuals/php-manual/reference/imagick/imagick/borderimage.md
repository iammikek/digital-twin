<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagick/borderimage.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Imagick::borderImage

Surrounds the image with a border

# Description

    bool Imagick::borderImage(mixed $bordercolor, int $width, int $height)

Surrounds the image with a border of the color defined by the bordercolor ImagickPixel object.

# Parameters

`bordercolor`  
ImagickPixel object or a string containing the border color

`width`  
Border width

`height`  
Border height

# Return Values

# Changelog

| Version | Description |
|----|----|
| PECL imagick 2.1.0 | Now allows a string representing the color as the first parameter. Previous versions allow only an ImagickPixel object. |

# Examples

<div class="example">

<div class="title">

`Imagick::borderImage`

</div>

```
      
<?php
function borderImage($imagePath, $color, $width, $height) {
    $imagick = new \Imagick(realpath($imagePath));
    $imagick->borderImage($color, $width, $height);
    header("Content-Type: image/jpg");
    echo $imagick->getImageBlob();
}

?>

      
```

</div>
