<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagick/levelimage.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Imagick::levelImage

Adjusts the levels of an image

# Description

    bool Imagick::levelImage(float $blackPoint, float $gamma, float $whitePoint, [int $channel = Imagick::CHANNEL_DEFAULT])

Adjusts the levels of an image by scaling the colors falling between specified white and black points to the full available quantum range. The parameters provided represent the black, mid, and white points. The black point specifies the darkest color in the image. Colors darker than the black point are set to zero. Mid point specifies a gamma correction to apply to the image. White point specifies the lightest color in the image. Colors brighter than the white point are set to the maximum quantum value.

# Parameters

`blackPoint`  
The image black point

`gamma`  
The gamma value

`whitePoint`  
The image white point

`channel`  
Provide any channel constant that is valid for your channel mode. To apply to more than one channel, combine channeltype constants using bitwise operators. Refer to this list of [channel constants](#imagick.constants.channel).

# Return Values

# Errors/Exceptions

# Examples

<div class="example">

<div class="title">

`Imagick::levelImage`

</div>

```
      
<?php
function levelImage($blackPoint, $gamma, $whitePoint) {
    $imagick = new \Imagick();
    $imagick->newPseudoimage(500, 500, 'gradient:black-white');

    $imagick->setFormat('png');
    $quantum = $imagick->getQuantum();
    $imagick->levelImage($blackPoint / 100 , $gamma, $quantum * $whitePoint / 100);

    header("Content-Type: image/png");
    echo $imagick->getImageBlob();
}

?>

      
```

</div>
