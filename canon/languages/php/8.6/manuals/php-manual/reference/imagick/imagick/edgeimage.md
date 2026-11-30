<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagick/edgeimage.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Imagick::edgeImage

Enhance edges within the image

# Description

    bool Imagick::edgeImage(float $radius)

Enhance edges within the image with a convolution filter of the given radius. Use radius 0 and it will be auto-selected.

# Parameters

`radius`  
The radius of the operation.

# Return Values

# Errors/Exceptions

# Examples

<div class="example">

<div class="title">

`Imagick::edgeImage`

</div>

```
      
<?php
function edgeImage($imagePath, $radius) {
    $imagick = new \Imagick(realpath($imagePath));
    $imagick->edgeImage($radius);
    header("Content-Type: image/jpg");
    echo $imagick->getImageBlob();
}

?>

      
```

</div>
