<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagick/shadowimage.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Imagick::shadowImage

Simulates an image shadow

# Description

    bool Imagick::shadowImage(float $opacity, float $sigma, int $x, int $y)

Simulates an image shadow.

# Parameters

`opacity`  

`sigma`  

`x`  

`y`  

# Return Values

# Examples

<div class="example">

<div class="title">

`Imagick::shadowImage`

</div>

```
      
<?php
function shadowImage($imagePath) {
    $imagick = new \Imagick(realpath($imagePath));
    $imagick->shadowImage(0.4, 10, 50, 5);
    header("Content-Type: image/jpg");
    echo $imagick->getImageBlob();
}

?>

      
```

</div>
