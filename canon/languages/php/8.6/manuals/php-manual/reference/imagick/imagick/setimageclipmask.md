<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagick/setimageclipmask.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Imagick::setImageClipMask

Sets image clip mask

# Description

    bool Imagick::setImageClipMask(Imagick $clip_mask)

Sets image clip mask from another Imagick object.

# Parameters

`clip_mask`  
The Imagick object containing the clip mask

# Return Values

# Errors/Exceptions

# Examples

<div class="example">

<div class="title">

`Imagick::setImageClipMask`

</div>

```
      
<?php
function setImageClipMask($imagePath) {
    $imagick = new \Imagick();
    $imagick->readImage(realpath($imagePath));

    $width = $imagick->getImageWidth();
    $height = $imagick->getImageHeight();

    $clipMask = new \Imagick();
    $clipMask->newPseudoImage(
        $width,
        $height,
        "canvas:transparent"
    );

    $draw = new \ImagickDraw();
    $draw->setFillColor('white');
    $draw->circle(
        $width / 2,
        $height / 2,
        ($width / 2) + ($width / 4),
        $height / 2
    );
    $clipMask->drawImage($draw);
    $imagick->setImageClipMask($clipMask);

    $imagick->negateImage(false);
    $imagick->setFormat("png");

    header("Content-Type: image/png");
    echo $imagick->getImagesBlob();
    
}

?>

      
```

</div>
