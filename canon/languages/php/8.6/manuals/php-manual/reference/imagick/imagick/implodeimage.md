<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagick/implodeimage.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Imagick::implodeImage

Creates a new image as a copy

# Description

    bool Imagick::implodeImage(float $radius)

Creates a new image that is a copy of an existing one with the image pixels "imploded" by the specified percentage.

# Parameters

`radius`  
The radius of the implode

# Return Values

# Errors/Exceptions

# Examples

<div class="example">

<div class="title">

`Imagick::implodeImage`

</div>

```
      
<?php
function implodeImage($imagePath) {
    $imagick = new \Imagick(realpath($imagePath));
    $imagick->implodeImage(0.0001);
    header("Content-Type: image/jpg");
    echo $imagick->getImageBlob();

}

?>

      
```

</div>
