<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagick/convolveimage.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Imagick::convolveImage

Applies a custom convolution kernel to the image

# Description

    bool Imagick::convolveImage(array $kernel, [int $channel = Imagick::CHANNEL_DEFAULT])

Applies a custom convolution kernel to the image.

# Parameters

`kernel`  
The convolution kernel

`channel`  
Provide any channel constant that is valid for your channel mode. To apply to more than one channel, combine channeltype constants using bitwise operators. Refer to this list of [channel constants](#imagick.constants.channel).

# Return Values

# Errors/Exceptions

# Examples

<div class="example">

<div class="title">

`Imagick::convolveImage`

</div>

```
      
<?php
function convolveImage($imagePath, $bias, $kernelMatrix) {
    $imagick = new \Imagick(realpath($imagePath));    
    //$edgeFindingKernel = [-1, -1, -1, -1, 8, -1, -1, -1, -1,];
    $imagick->setImageBias($bias * \Imagick::getQuantum());
    $imagick->convolveImage($kernelMatrix);
    header("Content-Type: image/jpg");
    echo $imagick->getImageBlob();
}

?>

      
```

</div>
