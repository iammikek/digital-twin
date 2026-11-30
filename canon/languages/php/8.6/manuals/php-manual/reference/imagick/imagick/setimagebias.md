<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagick/setimagebias.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Imagick::setImageBias

Sets the image bias for any method that convolves an image

# Description

    bool Imagick::setImageBias(float $bias)

Sets the image bias for any method that convolves an image (e.g. Imagick::ConvolveImage()).

# Parameters

`bias`  

# Return Values

# Errors/Exceptions

# Examples

<div class="example">

<div class="title">

`Imagick::setImageBias`

</div>

```
      
<?php
//requires ImageMagick version 6.9.0-1 to have an effect on convolveImage
function setImageBias($bias) {
    $imagick = new \Imagick(realpath("images/stack.jpg"));

    $xKernel = array(
        -0.70, 0, 0.70,
        -0.70, 0, 0.70,
        -0.70, 0, 0.70
    );

    $imagick->setImageBias($bias * \Imagick::getQuantum());
    $imagick->convolveImage($xKernel, \Imagick::CHANNEL_ALL);

    $imagick->setImageFormat('png');
    
    header('Content-type: image/png');
    echo $imagick->getImageBlob();
}

?>

      
```

</div>
