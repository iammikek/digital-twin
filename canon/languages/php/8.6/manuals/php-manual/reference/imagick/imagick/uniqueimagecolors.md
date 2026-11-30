<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagick/uniqueimagecolors.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Imagick::uniqueImageColors

Discards all but one of any pixel color

# Description

    bool Imagick::uniqueImageColors()

Discards all but one of any pixel color.

# Parameters

# Return Values

# Examples

<div class="example">

<div class="title">

`Imagick::uniqueImageColors`

</div>

```
      
<?php
function uniqueImageColors($imagePath) {
    $imagick = new \Imagick(realpath($imagePath));
    //Reduce the image to 256 colours nicely.
    $imagick->quantizeImage(256, \Imagick::COLORSPACE_YIQ, 0, false, false);
    $imagick->uniqueImageColors();
    $imagick->scaleimage($imagick->getImageWidth(), $imagick->getImageHeight() * 20);
    header("Content-Type: image/png");
    echo $imagick->getImageBlob();
}

?>

      
```

</div>
