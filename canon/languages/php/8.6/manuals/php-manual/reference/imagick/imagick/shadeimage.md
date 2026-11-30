<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagick/shadeimage.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Imagick::shadeImage

Creates a 3D effect

# Description

    bool Imagick::shadeImage(bool $gray, float $azimuth, float $elevation)

Shines a distant light on an image to create a three-dimensional effect. You control the positioning of the light with azimuth and elevation; azimuth is measured in degrees off the x axis and elevation is measured in pixels above the Z axis.

# Parameters

`gray`  
A value other than zero shades the intensity of each pixel.

`azimuth`  
Defines the light source direction.

`elevation`  
Defines the light source direction.

# Return Values

# Errors/Exceptions

Throws ImagickException on failure.

# Examples

<div class="example">

<div class="title">

`Imagick::shadeImage`

</div>

```
      
<?php
function shadeImage($imagePath) {
    $imagick = new \Imagick(realpath($imagePath));
    $imagick->shadeImage(true, 45, 20);
    header("Content-Type: image/jpg");
    echo $imagick->getImageBlob();
}

?>

      
```

</div>
