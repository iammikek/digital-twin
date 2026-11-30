<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagick/vignetteimage.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Imagick::vignetteImage

Adds vignette filter to the image

# Description

    bool Imagick::vignetteImage(float $blackPoint, float $whitePoint, int $x, int $y)

Softens the edges of the image in vignette style.

# Parameters

`blackPoint`  
The black point.

`whitePoint`  
The white point

`x`  
X offset of the ellipse

`y`  
Y offset of the ellipse

# Return Values

# Examples

<div class="example">

<div class="title">

`Imagick::vignetteImage`

</div>

```
      
<?php
function vignetteImage($imagePath, $blackPoint, $whitePoint, $x, $y) {
    $imagick = new \Imagick(realpath($imagePath));
    $imagick->vignetteImage($blackPoint, $whitePoint, $x, $y);
    header("Content-Type: image/jpg");
    echo $imagick->getImageBlob();
}

?>

      
```

</div>

# See Also

`Imagick::waveImage`, `Imagick::swirlImage`
