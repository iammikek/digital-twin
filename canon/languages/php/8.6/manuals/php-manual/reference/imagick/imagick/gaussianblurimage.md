<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagick/gaussianblurimage.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Imagick::gaussianBlurImage

Blurs an image

# Description

    bool Imagick::gaussianBlurImage(float $radius, float $sigma, [int $channel = Imagick::CHANNEL_DEFAULT])

Blurs an image. We convolve the image with a Gaussian operator of the given radius and standard deviation (sigma). For reasonable results, the radius should be larger than sigma. Use a radius of 0 and selects a suitable radius for you.

# Parameters

`radius`  
The radius of the Gaussian, in pixels, not counting the center pixel.

`sigma`  
The standard deviation of the Gaussian, in pixels.

`channel`  
Provide any channel constant that is valid for your channel mode. To apply to more than one channel, combine channeltype constants using bitwise operators. Refer to this list of [channel constants](#imagick.constants.channel).

# Return Values

# Errors/Exceptions

# Examples

<div class="example">

<div class="title">

`Imagick::gaussianBlurImage`

</div>

```
      
<?php
function gaussianBlurImage($imagePath, $radius, $sigma, $channel) {
    $imagick = new \Imagick(realpath($imagePath));
    $imagick->gaussianBlurImage($radius, $sigma, $channel);
    header("Content-Type: image/jpg");
    echo $imagick->getImageBlob();
}

?>

      
```

</div>
