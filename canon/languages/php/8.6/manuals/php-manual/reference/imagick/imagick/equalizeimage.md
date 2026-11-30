<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagick/equalizeimage.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Imagick::equalizeImage

Equalizes the image histogram

# Description

    bool Imagick::equalizeImage()

Equalizes the image histogram.

# Parameters

# Return Values

# Errors/Exceptions

# Examples

<div class="example">

<div class="title">

`Imagick::equalizeImage`

</div>

```
      
<?php
function equalizeImage($imagePath) {
    $imagick = new \Imagick(realpath($imagePath));
    $imagick->equalizeImage();
    header("Content-Type: image/jpg");
    echo $imagick->getImageBlob();
}

?>

      
```

</div>
