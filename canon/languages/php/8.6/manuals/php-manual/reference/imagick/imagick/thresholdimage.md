<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagick/thresholdimage.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Imagick::thresholdImage

Changes the value of individual pixels based on a threshold

# Description

    bool Imagick::thresholdImage(float $threshold, [int $channel = Imagick::CHANNEL_DEFAULT])

Changes the value of individual pixels based on the intensity of each pixel compared to threshold. The result is a high-contrast, two color image.

# Parameters

`threshold`  

`channel`  

# Return Values

# Examples

<div class="example">

<div class="title">

`Imagick::thresholdImage`

</div>

```
      
<?php
function thresholdimage($imagePath, $threshold, $channel) {
    $imagick = new \Imagick(realpath($imagePath));
    $imagick->thresholdimage($threshold * \Imagick::getQuantum(), $channel);
    header("Content-Type: image/jpg");
    echo $imagick->getImageBlob();
}

?>

      
```

</div>
