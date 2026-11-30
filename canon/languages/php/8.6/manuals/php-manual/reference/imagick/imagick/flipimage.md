<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagick/flipimage.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Imagick::flipImage

Creates a vertical mirror image

# Description

    bool Imagick::flipImage()

Creates a vertical mirror image by reflecting the pixels around the central x-axis.

# Parameters

# Return Values

# Errors/Exceptions

# Examples

<div class="example">

<div class="title">

`Imagick::flipImage`

</div>

```
      
<?php
function flipImage($imagePath) {
    $imagick = new \Imagick(realpath($imagePath));
    $imagick->flipImage();
    header("Content-Type: image/jpg");
    echo $imagick->getImageBlob();
}

?>

      
```

</div>

# See Also

Imagick::flopimage
