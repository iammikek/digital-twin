<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagick/radialblurimage.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Imagick::radialBlurImage

Radial blurs an image

# Description

    bool Imagick::radialBlurImage(float $angle, [int $channel = Imagick::CHANNEL_DEFAULT])

Radial blurs an image.

# Parameters

`angle`  

`channel`  

# Return Values

# Examples

<div class="example">

<div class="title">

`Imagick::radialBlurImage`

</div>

```
      
<?php
function radialBlurImage($imagePath) {
    $imagick = new \Imagick(realpath($imagePath));
    //Blur 3 times with different radii
    $imagick->radialBlurImage(3);
    $imagick->radialBlurImage(5);
    $imagick->radialBlurImage(7);
    header("Content-Type: image/jpg");
    echo $imagick->getImageBlob();
}

?>

      
```

</div>
