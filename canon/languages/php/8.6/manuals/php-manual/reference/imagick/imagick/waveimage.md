<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagick/waveimage.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Imagick::waveImage

Applies wave filter to the image

# Description

    bool Imagick::waveImage(float $amplitude, float $length)

Applies a wave filter to the image.

# Parameters

`amplitude`  
The amplitude of the wave.

`length`  
The length of the wave.

# Return Values

# Errors/Exceptions

# Examples

<div class="example">

<div class="title">

WaveImage can be quite slow `Imagick::waveImage`

</div>

```
      
<?php
function waveImage($imagePath, $amplitude, $length) {
    $imagick = new \Imagick(realpath($imagePath));
    $imagick->waveImage($amplitude, $length);
    header("Content-Type: image/jpg");
    echo $imagick->getImageBlob();
}

?>

      
```

</div>

# See Also

`Imagick::solarizeImage`, `Imagick::oilpaintImage`, `Imagick::embossImage`, `Imagick::addNoiseImage`, `Imagick::swirlImage`
