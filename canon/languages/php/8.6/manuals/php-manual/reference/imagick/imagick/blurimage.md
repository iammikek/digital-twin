<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagick/blurimage.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Imagick::blurImage

Adds blur filter to image

# Description

    bool Imagick::blurImage(float $radius, float $sigma, [int $channel])

Adds blur filter to image. Optional third parameter to blur a specific channel.

# Parameters

`radius`  
Blur radius

`sigma`  
Standard deviation

`channel`  
The [Channeltype](#imagick.constants.channel) constant. When not supplied, all channels are blurred.

# Return Values

# Errors/Exceptions

# Examples

<div class="example">

<div class="title">

Using `Imagick::blurImage`:

</div>

Blur an image, then display to the browser.

```
<?php

header('Content-type: image/jpeg');

$image = new Imagick('test.jpg');

$image->blurImage(5,3);
echo $image;

?>

    
```

</div>

# See Also

`Imagick::adaptiveBlurImage`, `Imagick::motionBlurImage`, `Imagick::radialBlurImage`
