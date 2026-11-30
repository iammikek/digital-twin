<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagick/textureimage.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Imagick::textureImage

Repeatedly tiles the texture image

# Description

    Imagick Imagick::textureImage(Imagick $texture_wand)

Repeatedly tiles the texture image across and down the image canvas.

# Parameters

`texture_wand`  
Imagick object to use as texture image

# Return Values

Returns a new Imagick object that has the repeated texture applied.

# Errors/Exceptions

# Examples

<div class="example">

<div class="title">

`Imagick::textureImage`

</div>

```
      
<?php
function textureImage($imagePath) {
    $image = new \Imagick();
    $image->newImage(640, 480, new \ImagickPixel('pink'));
    $image->setImageFormat("jpg");
    $texture = new \Imagick(realpath($imagePath));
    $texture->scaleimage($image->getimagewidth() / 4, $image->getimageheight() / 4);
    $image = $image->textureImage($texture);
    header("Content-Type: image/jpg");
    echo $image;
}

?>

      
```

</div>
