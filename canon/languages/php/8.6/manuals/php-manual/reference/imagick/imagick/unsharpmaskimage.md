<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagick/unsharpmaskimage.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Imagick::unsharpMaskImage

Sharpens an image

# Description

    bool Imagick::unsharpMaskImage(float $radius, float $sigma, float $amount, float $threshold, [int $channel = Imagick::CHANNEL_DEFAULT])

Sharpens an image. We convolve the image with a Gaussian operator of the given radius and standard deviation (sigma). For reasonable results, radius should be larger than sigma. Use a radius of 0 and Imagick::UnsharpMaskImage() selects a suitable radius for you.

# Parameters

`radius`  

`sigma`  

`amount`  

`threshold`  

`channel`  

# Return Values

# Errors/Exceptions

# Examples

<div class="example">

<div class="title">

`Imagick::unsharpMaskImage`

</div>

```
      
<?php
function unsharpMaskImage($imagePath, $radius, $sigma, $amount, $unsharpThreshold) {
    $imagick = new \Imagick(realpath($imagePath));
    $imagick->unsharpMaskImage($radius, $sigma, $amount, $unsharpThreshold);
    header("Content-Type: image/jpg");
    echo $imagick->getImageBlob();
}

?>

      
```

</div>
