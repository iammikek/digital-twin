<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagick/oilpaintimage.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Imagick::oilPaintImage

Simulates an oil painting

# Description

    bool Imagick::oilPaintImage(float $radius)

Applies a special effect filter that simulates an oil painting. Each pixel is replaced by the most frequent color occurring in a circular region defined by radius.

# Parameters

`radius`  
The radius of the circular neighborhood.

# Return Values

# Examples

<div class="example">

<div class="title">

`Imagick::oilPaintImage`

</div>

```
      
<?php
function oilPaintImage($imagePath, $radius) {
    $imagick = new \Imagick(realpath($imagePath));
    $imagick->oilPaintImage($radius);
    header("Content-Type: image/jpg");
    echo $imagick->getImageBlob();
}

?>

      
```

</div>
