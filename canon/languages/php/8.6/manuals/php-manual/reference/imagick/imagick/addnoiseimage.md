<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagick/addnoiseimage.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Imagick::addNoiseImage

Adds random noise to the image

# Description

    bool Imagick::addNoiseImage(int $noise_type, [int $channel = Imagick::CHANNEL_DEFAULT])

Adds random noise to the image.

# Parameters

`noise_type`  
The type of the noise. Refer to this list of [noise constants](#imagick.constants.noise).

`channel`  

# Return Values

# Examples

<div class="example">

<div class="title">

`Imagick::addNoiseImage`

</div>

```
      
<?php
function addNoiseImage($noiseType, $imagePath, $channel) {
    $imagick = new \Imagick(realpath($imagePath));
    $imagick->addNoiseImage($noiseType, $channel);
    header("Content-Type: image/jpg");
    echo $imagick->getImageBlob();
}

?>

      
```

</div>
