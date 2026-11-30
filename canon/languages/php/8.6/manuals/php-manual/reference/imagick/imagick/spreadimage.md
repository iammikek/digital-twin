<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagick/spreadimage.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Imagick::spreadImage

Randomly displaces each pixel in a block

# Description

    bool Imagick::spreadImage(float $radius)

Special effects method that randomly displaces each pixel in a block defined by the radius parameter.

# Parameters

`radius`  

# Return Values

# Errors/Exceptions

# Examples

<div class="example">

<div class="title">

`Imagick::spreadImage`

</div>

```
      
<?php
function spreadImage($imagePath, $radius) {
    $imagick = new \Imagick(realpath($imagePath));
    $imagick->spreadImage($radius);
    header("Content-Type: image/jpg");
    echo $imagick->getImageBlob();
}

?>

      
```

</div>
