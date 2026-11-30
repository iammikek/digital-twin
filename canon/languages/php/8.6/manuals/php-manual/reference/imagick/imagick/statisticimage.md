<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagick/statisticimage.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Imagick::statisticImage

Modifies image using a statistics function

# Description

    bool Imagick::statisticImage(int $type, int $width, int $height, [int $channel = Imagick::CHANNEL_DEFAULT])

Replace each pixel with corresponding statistic from the neighborhood of the specified width and height.

# Parameters

`type`  

`width`  

`height`  

`channel`  

# Return Values

# Examples

<div class="example">

<div class="title">

`Imagick::statisticImage`

</div>

```
      
<?php
function statisticImage($imagePath, $statisticType, $width, $height, $channel) {
    $imagick = new \Imagick(realpath($imagePath));

    $imagick->statisticImage(
        $statisticType,
        $width,
        $height,
        $channel
    );

    header("Content-Type: image/jpg");
    echo $imagick->getImageBlob();
}

statisticImage($imagePath, \Imagick::STATISTIC_MEDIAN, 5, 5, \Imagick::CHANNEL_DEFAULT);

?>

      
```

</div>
