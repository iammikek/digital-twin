<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagick/despeckleimage.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Imagick::despeckleImage

Reduces the speckle noise in an image

# Description

    bool Imagick::despeckleImage()

Reduces the speckle noise in an image while preserving the edges of the original image.

# Parameters

# Return Values

# Errors/Exceptions

# Examples

<div class="example">

<div class="title">

`Imagick::despeckleImage`

</div>

```
      
<?php
function despeckleImage($imagePath) {
    $imagick = new \Imagick(realpath($imagePath));
    $imagick->despeckleImage();
    header("Content-Type: image/jpg");
    echo $imagick->getImageBlob();
}

?>

      
```

</div>
