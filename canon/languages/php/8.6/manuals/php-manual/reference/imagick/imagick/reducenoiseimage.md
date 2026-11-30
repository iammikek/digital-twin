<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagick/reducenoiseimage.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Imagick::reduceNoiseImage

Smooths the contours of an image

# Description

    bool Imagick::reduceNoiseImage(float $radius)

Smooths the contours of an image while still preserving edge information. The algorithm works by replacing each pixel with its neighbor closest in value. A neighbor is defined by radius. Use a radius of 0 and Imagick::reduceNoiseImage() selects a suitable radius for you.

# Parameters

`radius`  

# Return Values

# Errors/Exceptions

# Examples

<div class="example">

<div class="title">

`Imagick::reduceNoiseImage`

</div>

```
      
<?php
function reduceNoiseImage($imagePath, $reduceNoise) {
    $imagick = new \Imagick(realpath($imagePath));
    @$imagick->reduceNoiseImage($reduceNoise);
    header("Content-Type: image/jpg");
    echo $imagick->getImageBlob();
}

?>

      
```

</div>
