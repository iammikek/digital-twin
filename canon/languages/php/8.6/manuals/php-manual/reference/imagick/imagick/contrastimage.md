<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagick/contrastimage.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Imagick::contrastImage

Change the contrast of the image

# Description

    bool Imagick::contrastImage(bool $sharpen)

Enhances the intensity differences between the lighter and darker elements of the image. Set sharpen to a value other than 0 to increase the image contrast otherwise the contrast is reduced.

# Parameters

`sharpen`  
The sharpen value

# Return Values

# Errors/Exceptions

# Examples

<div class="example">

<div class="title">

`Imagick::contrastImage`

</div>

```
      
<?php
function contrastImage($imagePath, $contrastType) {
    $imagick = new \Imagick(realpath($imagePath));
    if ($contrastType != 2) {
        $imagick->contrastImage($contrastType);
    }

    header("Content-Type: image/jpg");
    echo $imagick->getImageBlob();
}

?>

      
```

</div>
