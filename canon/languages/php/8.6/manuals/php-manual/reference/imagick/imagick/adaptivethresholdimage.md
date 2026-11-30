<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagick/adaptivethresholdimage.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Imagick::adaptiveThresholdImage

Selects a threshold for each pixel based on a range of intensity

# Description

    bool Imagick::adaptiveThresholdImage(int $width, int $height, int $offset)

Selects an individual threshold for each pixel based on the range of intensity values in its local neighborhood. This allows for thresholding of an image whose global intensity histogram doesn't contain distinctive peaks.

# Parameters

`width`  
Width of the local neighborhood.

`height`  
Height of the local neighborhood.

`offset`  
The mean offset

# Return Values

# Examples

<div class="example">

<div class="title">

`Imagick::adaptiveThresholdImage`

</div>

```
      
<?php
function adaptiveThresholdImage($imagePath, $width, $height, $adaptiveOffset) {
    $imagick = new \Imagick(realpath($imagePath));
    $adaptiveOffsetQuantum = intval($adaptiveOffset * \Imagick::getQuantum());
    $imagick->adaptiveThresholdImage($width, $height, $adaptiveOffsetQuantum);
    header("Content-Type: image/jpg");
    echo $imagick->getImageBlob();
}

?>

      
```

</div>
