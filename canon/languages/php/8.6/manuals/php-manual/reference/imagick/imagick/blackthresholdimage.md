<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagick/blackthresholdimage.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Imagick::blackThresholdImage

Forces all pixels below the threshold into black

# Description

    bool Imagick::blackThresholdImage(mixed $threshold)

Is like Imagick::thresholdImage() but forces all pixels below the threshold into black while leaving all pixels above the threshold unchanged.

# Parameters

`threshold`  
The threshold below which everything turns black

# Return Values

# Changelog

| Version | Description |
|----|----|
| PECL imagick 2.1.0 | Now allows a string representing the color as a parameter. Previous versions allow only an ImagickPixel object. |

# Examples

<div class="example">

<div class="title">

`Imagick::blackThresholdImage`

</div>

```
      
<?php
function blackThresholdImage($imagePath, $thresholdColor) {
    $imagick = new \Imagick(realpath($imagePath));
    $imagick->blackthresholdimage($thresholdColor);
    header("Content-Type: image/jpg");
    echo $imagick->getImageBlob();
}

?>

      
```

</div>
