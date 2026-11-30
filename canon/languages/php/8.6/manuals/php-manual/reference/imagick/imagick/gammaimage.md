<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagick/gammaimage.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Imagick::gammaImage

Gamma-corrects an image

# Description

    bool Imagick::gammaImage(float $gamma, [int $channel = Imagick::CHANNEL_DEFAULT])

Gamma-corrects an image. The same image viewed on different devices will have perceptual differences in the way the image's intensities are represented on the screen. Specify individual gamma levels for the red, green, and blue channels, or adjust all three with the gamma parameter. Values typically range from 0.8 to 2.3.

# Parameters

`gamma`  
The amount of gamma-correction.

`channel`  
Provide any channel constant that is valid for your channel mode. To apply to more than one channel, combine channeltype constants using bitwise operators. Refer to this list of [channel constants](#imagick.constants.channel).

# Return Values

# Errors/Exceptions

# Examples

<div class="example">

<div class="title">

`Imagick::gammaImage`

</div>

```
      
<?php
function gammaImage($imagePath, $gamma, $channel) {
    $imagick = new \Imagick(realpath($imagePath));
    $imagick->gammaImage($gamma, $channel);
    header("Content-Type: image/jpg");
    echo $imagick->getImageBlob();
}

?>

      
```

</div>
