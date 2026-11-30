<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagick/magnifyimage.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Imagick::magnifyImage

Scales an image proportionally 2x

# Description

    bool Imagick::magnifyImage()

Is a convenience method that scales an image proportionally to twice its original size.

# Parameters

# Return Values

# Errors/Exceptions

# Examples

<div class="example">

<div class="title">

`Imagick::magnifyImage`

</div>

```
      
<?php
function magnifyImage($imagePath) {
    $imagick = new \Imagick(realpath($imagePath));
    $imagick->magnifyImage();
    header("Content-Type: image/jpg");
    echo $imagick->getImageBlob();
}

?>

      
```

</div>
