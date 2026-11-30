<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagick/transposeimage.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Imagick::transposeImage

Creates a vertical mirror image

# Description

    bool Imagick::transposeImage()

Creates a vertical mirror image by reflecting the pixels around the central x-axis while rotating them 90-degrees.

# Parameters

# Return Values

# Examples

<div class="example">

<div class="title">

`Imagick::transposeImage`

</div>

```
      
<?php
function transposeImage($imagePath) {
    $imagick = new \Imagick(realpath($imagePath));
    $imagick->transposeImage();
    header("Content-Type: image/jpg");
    echo $imagick->getImageBlob();
}

?>

      
```

</div>

# See Also

`Imagick::transverseImage`
