<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagick/sketchimage.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Imagick::sketchImage

Simulates a pencil sketch

# Description

    bool Imagick::sketchImage(float $radius, float $sigma, float $angle)

Simulates a pencil sketch. We convolve the image with a Gaussian operator of the given radius and standard deviation (sigma). For reasonable results, radius should be larger than sigma. Use a radius of 0 and Imagick::sketchImage() selects a suitable radius for you. Angle gives the angle of the blurring motion.

# Parameters

`radius`  
The radius of the Gaussian, in pixels, not counting the center pixel

`sigma`  
The standard deviation of the Gaussian, in pixels.

`angle`  
Apply the effect along this angle.

# Return Values

# Examples

<div class="example">

<div class="title">

`Imagick::sketchImage`

</div>

```
      
<?php
function sketchImage($imagePath, $radius, $sigma, $angle) {
    $imagick = new \Imagick(realpath($imagePath));
    $imagick->sketchimage($radius, $sigma, $angle);
    header("Content-Type: image/jpg");
    echo $imagick->getImageBlob();
}

?>

      
```

</div>
