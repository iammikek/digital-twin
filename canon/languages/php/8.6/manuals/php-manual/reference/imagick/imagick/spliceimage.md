<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagick/spliceimage.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Imagick::spliceImage

Splices a solid color into the image

# Description

    bool Imagick::spliceImage(int $width, int $height, int $x, int $y)

Splices a solid color into the image.

# Parameters

`width`  

`height`  

`x`  

`y`  

# Return Values

# Examples

<div class="example">

<div class="title">

`Imagick::spliceImage`

</div>

```
      
<?php
function spliceImage($imagePath, $startX, $startY, $width, $height) {
    $imagick = new \Imagick(realpath($imagePath));
    $imagick->spliceImage($width, $height, $startX, $startY);
    header("Content-Type: image/jpg");
    echo $imagick->getImageBlob();
}

?>

      
```

</div>
