<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagick/posterizeimage.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Imagick::posterizeImage

Reduces the image to a limited number of color level

# Description

    bool Imagick::posterizeImage(int $levels, bool $dither)

Reduces the image to a limited number of color level.

# Parameters

`levels`  

`dither`  

# Return Values

# Examples

<div class="example">

<div class="title">

`Imagick::posterizeImage`

</div>

```
      
<?php
function posterizeImage($imagePath, $posterizeType, $numberLevels) {
    $imagick = new \Imagick(realpath($imagePath));
    $imagick->posterizeImage($numberLevels, $posterizeType);
    $imagick->setImageFormat('png');
    header("Content-Type: image/png");
    echo $imagick->getImageBlob();
}

posterizeImage($imagePath, \Imagick::DITHERMETHOD_RIEMERSMA, 8);

?>

      
```

</div>
