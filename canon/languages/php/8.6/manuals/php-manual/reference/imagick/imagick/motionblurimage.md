<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagick/motionblurimage.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Imagick::motionBlurImage

Simulates motion blur

# Description

    bool Imagick::motionBlurImage(float $radius, float $sigma, float $angle, [int $channel = Imagick::CHANNEL_DEFAULT])

Simulates motion blur. We convolve the image with a Gaussian operator of the given radius and standard deviation (sigma). For reasonable results, radius should be larger than sigma. Use a radius of 0 and MotionBlurImage() selects a suitable radius for you. Angle gives the angle of the blurring motion.

# Parameters

`radius`  
The radius of the Gaussian, in pixels, not counting the center pixel.

`sigma`  
The standard deviation of the Gaussian, in pixels.

`angle`  
Apply the effect along this angle.

`channel`  
Provide any channel constant that is valid for your channel mode. To apply to more than one channel, combine channeltype constants using bitwise operators. Refer to this list of [channel constants](#imagick.constants.channel). The channel argument affects only if Imagick is compiled against ImageMagick version 6.4.4 or greater.

# Return Values

# Examples

<div class="example">

<div class="title">

`Imagick::motionBlurImage`

</div>

```
      
<?php
function motionBlurImage($imagePath, $radius, $sigma, $angle, $channel) {
    $imagick = new \Imagick(realpath($imagePath));
    $imagick->motionBlurImage($radius, $sigma, $angle, $channel);
    header("Content-Type: image/jpg");
    echo $imagick->getImageBlob();
}

?>

      
```

</div>
