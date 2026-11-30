<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagick/negateimage.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Imagick::negateImage

Negates the colors in the reference image

# Description

    bool Imagick::negateImage(bool $gray, [int $channel = Imagick::CHANNEL_DEFAULT])

Negates the colors in the reference image. The Grayscale option means that only grayscale values within the image are negated.

# Parameters

`gray`  
Whether to only negate grayscale pixels within the image.

`channel`  
Provide any channel constant that is valid for your channel mode. To apply to more than one channel, combine channeltype constants using bitwise operators. Refer to this list of [channel constants](#imagick.constants.channel).

# Return Values

# Errors/Exceptions

# Examples

<div class="example">

<div class="title">

`Imagick::negateImage`

</div>

```
      
<?php
function negateImage($imagePath, $grayOnly, $channel) {
    $imagick = new \Imagick(realpath($imagePath));
    $imagick->negateImage($grayOnly, $channel);
    header("Content-Type: image/jpg");
    echo $imagick->getImageBlob();
}

?>

      
```

</div>
