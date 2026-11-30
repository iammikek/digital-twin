<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagick/compareimagelayers.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Imagick::compareImageLayers

Returns the maximum bounding region between images

# Description

    Imagick Imagick::compareImageLayers(int $method)

Compares each image with the next in a sequence and returns the maximum bounding region of any pixel differences it discovers.

# Parameters

`method`  
One of the [layer method constants](#imagick.constants.layermethod).

# Return Values

# Errors/Exceptions

# Examples

<div class="example">

<div class="title">

Using `Imagick::compareImageLayers`

</div>

Comparing image layers

```
<?php
/* create new imagick object */
$im = new Imagick("test.gif");

/* optimize the image layers */
$result = $im->compareImageLayers(imagick::LAYERMETHOD_COALESCE);

/* work on the $result */
?>

    
```

</div>

# See Also

`Imagick::optimizeImageLayers`, `Imagick::writeImages`, `Imagick::writeImage`
