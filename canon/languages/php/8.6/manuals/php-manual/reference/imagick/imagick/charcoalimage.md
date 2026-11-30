<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagick/charcoalimage.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Imagick::charcoalImage

Simulates a charcoal drawing

# Description

    bool Imagick::charcoalImage(float $radius, float $sigma)

Simulates a charcoal drawing.

# Parameters

`radius`  
The radius of the Gaussian, in pixels, not counting the center pixel

`sigma`  
The standard deviation of the Gaussian, in pixels

# Return Values

# Examples

<div class="example">

<div class="title">

`Imagick::charcoalImage`

</div>

```
      
<?php
function charcoalImage($imagePath, $radius, $sigma) {
    $imagick = new \Imagick(realpath($imagePath));
    $imagick->charcoalImage($radius, $sigma);
    header("Content-Type: image/jpg");
    echo $imagick->getImageBlob();
}

?>

      
```

</div>
