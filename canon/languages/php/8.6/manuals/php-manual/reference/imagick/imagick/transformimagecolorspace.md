<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagick/transformimagecolorspace.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Imagick::transformImageColorspace

Transforms an image to a new colorspace

# Description

    bool Imagick::transformImageColorspace(int $colorspace)

Transforms an image to a new colorspace.

# Parameters

`colorspace`  
The colorspace the image should be transformed to, one of the [COLORSPACE constants](#imagick.constants.colorspace) e.g. Imagick::COLORSPACE_CMYK.

# Return Values

# Examples

<div id="classname.methodname.example.basic" class="example">

<div class="title">

Imagick::transformImageColorspace example

</div>

Transforms an image to a new colorspace, and then extracts a single channel so that the individual channel values can be viewed.

```
<?php
function transformImageColorspace($imagePath, $colorSpace, $channel) {
    $imagick = new \Imagick(realpath($imagePath));
    $imagick->transformimagecolorspace($colorSpace);
    //channel should be one of the channel constants e.g. \Imagick::CHANNEL_BLUE 
    $imagick->separateImageChannel($channel);
    header("Content-Type: image/jpg");
    echo $imagick->getImageBlob();
}
?>

   
```

</div>

# See Also

Imagick::setColorSpace
