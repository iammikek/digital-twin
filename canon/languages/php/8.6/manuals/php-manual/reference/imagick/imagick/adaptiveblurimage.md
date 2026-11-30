<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagick/adaptiveblurimage.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Imagick::adaptiveBlurImage

Adds adaptive blur filter to image

# Description

    bool Imagick::adaptiveBlurImage(float $radius, float $sigma, [int $channel = Imagick::CHANNEL_DEFAULT])

Adds an adaptive blur filter to image. The intensity of an adaptive blur depends is dramatically decreased at edge of the image, whereas a standard blur is uniform across the image.

# Parameters

`radius`  
The radius of the Gaussian, in pixels, not counting the center pixel. Provide a value of 0 and the radius will be chosen automagically.

`sigma`  
The standard deviation of the Gaussian, in pixels.

`channel`  

# Return Values

# Errors/Exceptions

# Examples

<div class="example">

<div class="title">

Using `Imagick::adaptiveBlurImage`:

</div>

Adaptively blur an image, then display to the browser.

```
<?php

header('Content-type: image/jpeg');

$image = new Imagick('test.jpg');

$image->adaptiveBlurImage(5,3);
echo $image;

?>

    
```

![Output of example : Using Imagick::adaptiveBlurImage()](en/reference/imagick/figures/adaptiveBlurImage.gif)

</div>

# See Also

`Imagick::blurImage`, `Imagick::motionBlurImage`, `Imagick::radialBlurImage`
