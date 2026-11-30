<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagick/transverseimage.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Imagick::transverseImage

Creates a horizontal mirror image

# Description

    bool Imagick::transverseImage()

Creates a horizontal mirror image by reflecting the pixels around the central y-axis while rotating them 270-degrees.

# Parameters

# Return Values

# Examples

<div class="example">

<div class="title">

`Imagick::transverseImage`

</div>

```
      
<?php
function transverseImage($imagePath) {
    $imagick = new \Imagick(realpath($imagePath));
    $imagick->transverseImage();
    header("Content-Type: image/jpg");
    echo $imagick->getImageBlob();
}

?>

      
```

</div>

# See Also

`Imagick::transposeImage`
