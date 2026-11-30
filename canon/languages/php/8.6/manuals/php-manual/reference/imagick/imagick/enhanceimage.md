<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagick/enhanceimage.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Imagick::enhanceImage

Improves the quality of a noisy image

# Description

    bool Imagick::enhanceImage()

Applies a digital filter that improves the quality of a noisy image.

# Parameters

# Return Values

# Errors/Exceptions

# Examples

<div class="example">

<div class="title">

`Imagick::enhanceImage`

</div>

```
      
<?php
function enhanceImage($imagePath) {
    $imagick = new \Imagick(realpath($imagePath));
    $imagick->enhanceImage();
    header("Content-Type: image/jpg");
    echo $imagick->getImageBlob();
}

?>

      
```

</div>
