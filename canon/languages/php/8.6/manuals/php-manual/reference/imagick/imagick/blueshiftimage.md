<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagick/blueshiftimage.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Imagick::blueShiftImage

Mutes the colors of the image

# Description

    bool Imagick::blueShiftImage([float $factor = 1.5])

Mutes the colors of the image to simulate a scene at nighttime in the moonlight.

# Parameters

`factor`  

# Return Values

# Examples

<div class="example">

<div class="title">

`Imagick::blueShiftImage`

</div>

```
      
<?php
function blueShiftImage($imagePath, $blueShift) {
    $imagick = new \Imagick(realpath($imagePath));
    $imagick->blueShiftImage($blueShift);
    header("Content-Type: image/jpg");
    echo $imagick->getImageBlob();
}

?>

      
```

</div>
