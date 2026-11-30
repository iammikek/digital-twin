<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagick/resampleimage.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Imagick::resampleImage

Resample image to desired resolution

# Description

    bool Imagick::resampleImage(float $x_resolution, float $y_resolution, int $filter, float $blur)

Resample image to desired resolution.

# Parameters

`x_resolution`  

`y_resolution`  

`filter`  

`blur`  

# Return Values

# Examples

<div class="example">

<div class="title">

`Imagick::resampleImage`

</div>

```
      
<?php
function resampleImage($imagePath) {
    $imagick = new \Imagick(realpath($imagePath));

    $imagick->resampleImage(200, 200, \Imagick::FILTER_LANCZOS, 1);
    header("Content-Type: image/jpg");
    echo $imagick->getImageBlob();
}

?>

      
```

</div>
