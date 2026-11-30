<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagick/sharpenimage.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Imagick::sharpenImage

Sharpens an image

# Description

    bool Imagick::sharpenImage(float $radius, float $sigma, [int $channel = Imagick::CHANNEL_DEFAULT])

Sharpens an image. We convolve the image with a Gaussian operator of the given radius and standard deviation (sigma). For reasonable results, the radius should be larger than sigma. Use a radius of 0 and `Imagick::sharpenImage` selects a suitable radius for you.

# Parameters

`radius`  

`sigma`  

`channel`  

# Return Values

# Examples

<div class="example">

<div class="title">

`Imagick::sharpenImage`

</div>

```
      
<?php
function sharpenImage($imagePath, $radius, $sigma, $channel) {
    $imagick = new \Imagick(realpath($imagePath));
    $imagick->sharpenimage($radius, $sigma, $channel);
    header("Content-Type: image/jpg");
    echo $imagick->getImageBlob();
}

?>

      
```

</div>
