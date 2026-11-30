<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagick/segmentimage.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Imagick::segmentImage

Segments an image

# Description

    bool Imagick::segmentImage(int $COLORSPACE, float $cluster_threshold, float $smooth_threshold, [bool $verbose = false])

Analyses the image and identifies units that are similar.

# Parameters

`COLORSPACE`  
One of the [COLORSPACE constants](#imagick.constants.colorspace).

`cluster_threshold`  
A percentage describing minimum number of pixels contained in hexedra before it is considered valid.

`smooth_threshold`  
Eliminates noise from the histogram.

`verbose`  
Whether to output detailed information about recognised classes.

# Return Values

# Examples

<div class="example">

<div class="title">

`Imagick::segmentImage`

</div>

```
      
<?php
function segmentImage($imagePath, $colorSpace, $clusterThreshold, $smoothThreshold) {
    $imagick = new \Imagick(realpath($imagePath));
    $imagick->segmentImage($colorSpace, $clusterThreshold, $smoothThreshold);
    header("Content-Type: image/jpg");
    echo $imagick->getImageBlob();
}

segmentImage($imagePath, \Imagick::COLORSPACE_RGB, 5, 5);

?>

      
```

</div>
