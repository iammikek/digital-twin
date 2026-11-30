<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagick/solarizeimage.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Imagick::solarizeImage

Applies a solarizing effect to the image

# Description

    bool Imagick::solarizeImage(int $threshold)

Applies a special effect to the image, similar to the effect achieved in a photo darkroom by selectively exposing areas of photo sensitive paper to light. Threshold ranges from 0 to QuantumRange and is a measure of the extent of the solarization.

# Parameters

`threshold`  

# Return Values

# Examples

<div class="example">

<div class="title">

`Imagick::solarizeImage`

</div>

```
      
<?php
function solarizeImage($imagePath, $solarizeThreshold) {
    $imagick = new \Imagick(realpath($imagePath));
    $imagick->solarizeImage($solarizeThreshold * \Imagick::getQuantum());
    header("Content-Type: image/jpg");
    echo $imagick->getImageBlob();
}

?>

      
```

</div>
