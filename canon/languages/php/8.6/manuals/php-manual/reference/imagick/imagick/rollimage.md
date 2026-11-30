<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagick/rollimage.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Imagick::rollImage

Offsets an image

# Description

    bool Imagick::rollImage(int $x, int $y)

Offsets an image as defined by x and y.

# Parameters

`x`  
The X offset.

`y`  
The Y offset.

# Return Values

# Examples

<div class="example">

<div class="title">

`Imagick::rollImage`

</div>

```
      
<?php
function rollImage($imagePath, $rollX, $rollY) {
    $imagick = new \Imagick(realpath($imagePath));
    $imagick->rollimage($rollX, $rollY);
    header("Content-Type: image/jpg");
    echo $imagick->getImageBlob();
}

?>

      
```

</div>
