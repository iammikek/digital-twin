<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagick/compareimages.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Imagick::compareImages

Compares an image to a reconstructed image

# Description

    array Imagick::compareImages(Imagick $compare, int $metric)

Returns an array containing a reconstructed image and the difference between images.

# Parameters

`compare`  
An image to compare to.

`metric`  
Provide a valid metric type constant. Refer to this list of [metric constants](#imagick.constants.metric).

# Return Values

Returns an array containing a reconstructed image and the difference between images.

# Errors/Exceptions

# Examples

<div class="example">

<div class="title">

Using `Imagick::compareImages`:

</div>

Compare images and display the reconstructed image

```
<?php

$image1 = new imagick("image1.png");
$image2 = new imagick("image2.png");

$result = $image1->compareImages($image2, Imagick::METRIC_MEANSQUAREERROR);
$result[0]->setImageFormat("png");

header("Content-Type: image/png");
echo $result[0];

?>

    
```

</div>
