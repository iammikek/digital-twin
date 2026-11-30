<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagick/setsamplingfactors.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Imagick::setSamplingFactors

Sets the image sampling factors

# Description

    bool Imagick::setSamplingFactors(array $factors)

Sets the image sampling factors.

# Parameters

`factors`  

# Return Values

# Examples

<div class="example">

<div class="title">

`Imagick::setSamplingFactors`

</div>

```
      
<?php
function setSamplingFactors($imagePath) {

    $imagePath = "../imagick/images/FineDetail.png";
    $imagick = new \Imagick(realpath($imagePath));
    $imagick->setImageFormat('jpg');
    $imagick->setSamplingFactors(array('2x2', '1x1', '1x1'));

    $compressed = $imagick->getImageBlob();

    
    $reopen = new \Imagick();
    $reopen->readImageBlob($compressed);

    $reopen->resizeImage(
        $reopen->getImageWidth() * 4,
        $reopen->getImageHeight() * 4,
        \Imagick::FILTER_POINT,
        1
    );
    
    header("Content-Type: image/jpg");
    echo $reopen->getImageBlob();
}

?>

      
```

</div>
