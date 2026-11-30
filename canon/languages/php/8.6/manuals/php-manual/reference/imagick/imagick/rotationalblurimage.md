<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagick/rotationalblurimage.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Imagick::rotationalBlurImage

Rotational blurs an image

# Description

    bool Imagick::rotationalBlurImage(float $angle, [int $channel = Imagick::CHANNEL_DEFAULT])

Rotational blurs an image.

# Parameters

`angle`  
The angle to apply the blur over.

`channel`  

# Return Values

# Examples

<div class="example">

<div class="title">

`Imagick::rotationalBlurImage`

</div>

```
      
<?php
function rotationalBlurImage($imagePath) {
    $imagick = new \Imagick(realpath($imagePath));
    $imagick->rotationalBlurImage(3);
    $imagick->rotationalBlurImage(5);
    $imagick->rotationalBlurImage(7);
    header("Content-Type: image/jpg");
    echo $imagick->getImageBlob();
}

?>

      
```

</div>
