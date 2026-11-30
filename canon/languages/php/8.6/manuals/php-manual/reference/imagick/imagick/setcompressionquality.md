<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagick/setcompressionquality.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Imagick::setCompressionQuality

Sets the object's default compression quality

# Description

    bool Imagick::setCompressionQuality(int $quality)

Sets the object's default compression quality.

> [!CAUTION]
> This method only works for new images e.g. those created through Imagick::newPseudoImage. For existing images you should use Imagick::setImageCompressionQuality.

# Parameters

`quality`  
An `int` between 1 and 100, 1 = high compression, 100 low compression.

# Return Values

# Examples

<div class="example">

<div class="title">

`Imagick::setCompressionQuality`

</div>

```
      
<?php
function setCompressionQuality($imagePath, $quality) {

    $backgroundImagick = new \Imagick(realpath($imagePath));
    $imagick = new \Imagick();
    $imagick->setCompressionQuality($quality);
    $imagick->newPseudoImage(
        $backgroundImagick->getImageWidth(),
        $backgroundImagick->getImageHeight(),
        'canvas:white'
    );

    $imagick->compositeImage(
        $backgroundImagick,
        \Imagick::COMPOSITE_ATOP,
        0,
        0
    );
    
    $imagick->setFormat("jpg");    
    header("Content-Type: image/jpg");
    echo $imagick->getImageBlob();
}

?>

      
```

</div>
