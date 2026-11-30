<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagick/flopimage.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Imagick::flopImage

Creates a horizontal mirror image

# Description

    bool Imagick::flopImage()

Creates a horizontal mirror image by reflecting the pixels around the central y-axis.

# Parameters

# Return Values

# Errors/Exceptions

# Examples

<div class="example">

<div class="title">

`Imagick::flopImage`

</div>

```
      
<?php
function flopImage($imagePath) {
    $imagick = new \Imagick(realpath($imagePath));
    $imagick->flopImage();
    header("Content-Type: image/jpg");
    echo $imagick->getImageBlob();
}

?>

      
```

</div>

# See Also

Imagick::flipimage
