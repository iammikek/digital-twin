<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagick/affinetransformimage.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Imagick::affineTransformImage

Transforms an image

# Description

    bool Imagick::affineTransformImage(ImagickDraw $matrix)

Transforms an image as dictated by the affine matrix.

# Parameters

`matrix`  
The affine matrix

# Return Values

# Examples

<div class="example">

<div class="title">

`Imagick::affineTransformImage`

</div>

```
      
<?php
function affineTransformImage($imagePath) {
    $imagick = new \Imagick(realpath($imagePath));
    $draw = new \ImagickDraw();

    $angle = deg2rad(40);

    $affineRotate = array(
        "sx" => cos($angle), "sy" => cos($angle), 
        "rx" => sin($angle), "ry" => -sin($angle), 
        "tx" => 0, "ty" => 0,
    );

    $draw->affine($affineRotate);

    $imagick->affineTransformImage($draw);

    header("Content-Type: image/jpg");
    echo $imagick->getImageBlob();
}

?>

      
```

</div>
