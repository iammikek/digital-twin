<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagick/setimageresolution.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Imagick::setImageResolution

Sets the image resolution

# Description

    bool Imagick::setImageResolution(float $x_resolution, float $y_resolution)

Sets the image resolution.

# Parameters

`x_resolution`  

`y_resolution`  

# Return Values

# Errors/Exceptions

# Examples

<div class="example">

<div class="title">

`Imagick::setImageResolution`

</div>

```
      
<?php
function setImageResolution($imagePath) {
    $imagick = new \Imagick(realpath($imagePath));
    $imagick->setImageResolution(50, 50);
    
    header("Content-Type: image/jpg");
    echo $imagick->getImageBlob();
}

?>

      
```

</div>
