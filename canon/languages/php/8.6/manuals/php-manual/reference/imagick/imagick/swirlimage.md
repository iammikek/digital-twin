<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagick/swirlimage.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Imagick::swirlImage

Swirls the pixels about the center of the image

# Description

    bool Imagick::swirlImage(float $degrees)

Swirls the pixels about the center of the image, where degrees indicates the sweep of the arc through which each pixel is moved. You get a more dramatic effect as the degrees move from 1 to 360.

# Parameters

`degrees`  

# Return Values

# Errors/Exceptions

# Examples

<div class="example">

<div class="title">

`Imagick::swirlImage`

</div>

```
      
<?php
function swirlImage($imagePath, $swirl) {
    $imagick = new \Imagick(realpath($imagePath));
    $imagick->swirlImage($swirl);
    header("Content-Type: image/jpg");
    echo $imagick->getImageBlob();
}

?>

      
```

</div>
