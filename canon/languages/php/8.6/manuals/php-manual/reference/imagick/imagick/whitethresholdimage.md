<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagick/whitethresholdimage.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Imagick::whiteThresholdImage

Force all pixels above the threshold into white

# Description

    bool Imagick::whiteThresholdImage(mixed $threshold)

Is like Imagick::ThresholdImage() but force all pixels above the threshold into white while leaving all pixels below the threshold unchanged.

# Parameters

`threshold`  

# Return Values

# Changelog

| Version | Description |
|----|----|
| PECL imagick 2.1.0 | Now allows a string representing the color as a parameter. Previous versions allow only an ImagickPixel object. |

# Examples

<div class="example">

<div class="title">

`Imagick::whiteThresholdImage`

</div>

```
      
<?php
function whiteThresholdImage($imagePath, $color) {
    $imagick = new \Imagick(realpath($imagePath));
    $imagick->whiteThresholdImage($color);
    header("Content-Type: image/jpg");
    echo $imagick->getImageBlob();
}

?>

      
```

</div>
