<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagick/brightnesscontrastimage.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Imagick::brightnessContrastImage

Change the brightness and/or contrast of an image

# Description

    bool Imagick::brightnessContrastImage(float $brightness, float $contrast, [int $channel = Imagick::CHANNEL_DEFAULT])

Change the brightness and/or contrast of an image. It converts the brightness and contrast parameters into slope and intercept and calls a polynomial function to apply to the image.

# Parameters

`brightness`  

`contrast`  

`channel`  

# Return Values

# Examples

<div class="example">

<div class="title">

`Imagick::brightnessContrastImage`

</div>

```
      
<?php
function brightnessContrastImage($imagePath, $brightness, $contrast, $channel) {
    $imagick = new \Imagick(realpath($imagePath));
    $imagick->brightnessContrastImage($brightness, $contrast, $channel);
    header("Content-Type: image/jpg");
    echo $imagick->getImageBlob();
}

?>

      
```

</div>
