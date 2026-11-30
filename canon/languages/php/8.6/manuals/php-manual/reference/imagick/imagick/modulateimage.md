<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagick/modulateimage.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Imagick::modulateImage

Control the brightness, saturation, and hue

# Description

    bool Imagick::modulateImage(float $brightness, float $saturation, float $hue)

Lets you control the brightness, saturation, and hue of an image. Hue is the percentage of absolute rotation from the current position. For example 50 results in a counter-clockwise rotation of 90 degrees, 150 results in a clockwise rotation of 90 degrees, with 0 and 200 both resulting in a rotation of 180 degrees.

# Parameters

`brightness`  

`saturation`  

`hue`  

# Return Values

# Examples

<div class="example">

<div class="title">

`Imagick::modulateImage`

</div>

```
      
<?php
function modulateImage($imagePath, $hue, $brightness, $saturation) {
    $imagick = new \Imagick(realpath($imagePath));
    $imagick->modulateImage($brightness, $saturation, $hue);
    header("Content-Type: image/jpg");
    echo $imagick->getImageBlob();
}

?>

      
```

</div>
