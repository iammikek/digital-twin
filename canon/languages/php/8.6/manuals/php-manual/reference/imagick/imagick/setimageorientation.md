<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagick/setimageorientation.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Imagick::setImageOrientation

Sets the image orientation

# Description

    bool Imagick::setImageOrientation(int $orientation)

Sets the image orientation.

# Parameters

`orientation`  
One of the [orientation constants](#imagick.constants.orientation)

# Return Values

# Examples

<div class="example">

<div class="title">

`Imagick::setImageOrientation`

</div>

```
      
<?php
//Doesn't appear to do anything
function setImageOrientation($imagePath, $orientationType) {
    $imagick = new \Imagick(realpath($imagePath));
    $imagick->setImageOrientation($orientationType);
    header("Content-Type: image/jpg");
    echo $imagick->getImageBlob();
}

?>

      
```

</div>
