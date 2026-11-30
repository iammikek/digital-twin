<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagick/linearstretchimage.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Imagick::linearStretchImage

Stretches with saturation the image intensity

# Description

    bool Imagick::linearStretchImage(float $blackPoint, float $whitePoint)

Stretches with saturation the image intensity.

# Parameters

`blackPoint`  
The image black point

`whitePoint`  
The image white point

# Return Values

# Examples

<div class="example">

<div class="title">

`Imagick::linearStretchImage`

</div>

```
      
<?php
function linearStretchImage($imagePath, $blackThreshold, $whiteThreshold) {
    $imagick = new \Imagick(realpath($imagePath));
    $pixels = $imagick->getImageWidth() * $imagick->getImageHeight();
    $imagick->linearStretchImage($blackThreshold * $pixels, $whiteThreshold * $pixels);

    header("Content-Type: image/jpg");
    echo $imagick->getImageBlob();
}

?>

      
```

</div>
