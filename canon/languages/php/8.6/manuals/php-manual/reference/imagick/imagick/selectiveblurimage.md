<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagick/selectiveblurimage.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Imagick::selectiveBlurImage

Selectively blur an image within a contrast threshold

# Description

    bool Imagick::selectiveBlurImage(float $radius, float $sigma, float $threshold, [int $channel = Imagick::CHANNEL_DEFAULT])

Selectively blur an image within a contrast threshold. It is similar to the unsharpen mask that sharpens everything with contrast above a certain threshold.

# Parameters

`radius`  

`sigma`  

`threshold`  

`channel`  

# Return Values

# Examples

<div class="example">

<div class="title">

`Imagick::selectiveBlurImage`

</div>

```
      
<?php
function selectiveBlurImage($imagePath, $radius, $sigma, $threshold, $channel) {
    $imagick = new \Imagick(realpath($imagePath));
    $imagick->selectiveBlurImage($radius, $sigma, $threshold, $channel);
    header("Content-Type: image/jpg");
    echo $imagick->getImageBlob();
}

?>

      
```

</div>
