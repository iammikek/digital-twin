<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagick/randomthresholdimage.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Imagick::randomThresholdImage

Creates a high-contrast, two-color image

# Description

    bool Imagick::randomThresholdImage(float $low, float $high, [int $channel = Imagick::CHANNEL_DEFAULT])

Changes the value of individual pixels based on the intensity of each pixel compared to threshold. The result is a high-contrast, two color image.

# Parameters

`low`  
The low point

`high`  
The high point

`channel`  
Provide any channel constant that is valid for your channel mode. To apply to more than one channel, combine channeltype constants using bitwise operators. Refer to this list of [channel constants](#imagick.constants.channel).

# Return Values

# Examples

<div class="example">

<div class="title">

`Imagick::randomThresholdImage`

</div>

```
      
<?php
function randomThresholdimage($imagePath, $lowThreshold, $highThreshold, $channel) {
    $imagick = new \Imagick(realpath($imagePath));

    $imagick->randomThresholdimage(
        $lowThreshold * \Imagick::getQuantum(),
        $highThreshold * \Imagick::getQuantum(),
        $channel
    );
    header("Content-Type: image/jpg");
    echo $imagick->getImageBlob();
}

?>

      
```

</div>
