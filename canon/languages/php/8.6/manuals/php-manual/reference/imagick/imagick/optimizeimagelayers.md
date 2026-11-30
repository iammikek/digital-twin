<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagick/optimizeimagelayers.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Imagick::optimizeImageLayers

Removes repeated portions of images to optimize

# Description

    bool Imagick::optimizeImageLayers()

Compares each image the GIF disposed forms of the previous image in the sequence. From this it attempts to select the smallest cropped image to replace each frame, while preserving the results of the animation.

# Parameters

# Return Values

# Errors/Exceptions

# Examples

<div class="example">

<div class="title">

Using `Imagick::optimizeImageLayers`

</div>

Reading, optimizing and writing a GIF image

```
<?php
/* create new imagick object */
$im = new Imagick("test.gif");

/* optimize the image layers */
$im->optimizeImageLayers();

/* write the image back */
$im->writeImages("test_optimized.gif", true);
?>

    
```

</div>

# See Also

`Imagick::compareImageLayers`, `Imagick::writeImages`, `Imagick::writeImage`
