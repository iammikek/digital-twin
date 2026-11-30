<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagick/setimagecompressionquality.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Imagick::setImageCompressionQuality

Sets the image compression quality

# Description

    bool Imagick::setImageCompressionQuality(int $quality)

Sets the image compression quality.

# Parameters

`quality`  
The image compression quality as an integer

# Return Values

# Errors/Exceptions

# Examples

<div class="example">

<div class="title">

`Imagick::setImageCompressionQuality`

</div>

```
      
<?php
function setImageCompressionQuality($imagePath, $quality) {
    $imagick = new \Imagick(realpath($imagePath));
    $imagick->setImageCompressionQuality($quality);
    header("Content-Type: image/jpg");
    echo $imagick->getImageBlob();
}

?>

      
```

</div>
