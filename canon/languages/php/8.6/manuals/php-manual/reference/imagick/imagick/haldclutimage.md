<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagick/haldclutimage.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Imagick::haldClutImage

Replaces colors in the image

# Description

    bool Imagick::haldClutImage(Imagick $clut, [int $channel = Imagick::CHANNEL_DEFAULT])

Replaces colors in the image using a Hald lookup table. Hald images can be created using HALD color coder.

# Parameters

`clut`  
Imagick object containing the Hald lookup image.

`channel`  

# Return Values

# Errors/Exceptions

# Examples

<div class="example">

<div class="title">

`Imagick::haldClutImage`

</div>

```
      
<?php
function haldClutImage($imagePath) {
    $imagick = new \Imagick(realpath($imagePath));
    $imagickPalette = new \Imagick(realpath("images/hald/hald_8.png"));
    $imagickPalette->sepiatoneImage(55);
    $imagick->haldClutImage($imagickPalette);
    header("Content-Type: image/jpg");
    echo $imagick->getImageBlob();
}

?>

      
```

</div>
