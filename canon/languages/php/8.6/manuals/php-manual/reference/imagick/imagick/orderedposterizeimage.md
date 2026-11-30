<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagick/orderedposterizeimage.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Imagick::orderedPosterizeImage

Performs an ordered dither

# Description

    bool Imagick::orderedPosterizeImage(string $threshold_map, [int $channel = Imagick::CHANNEL_DEFAULT])

Performs an ordered dither based on a number of pre-defined dithering threshold maps, but over multiple intensity levels, which can be different for different channels, according to the input arguments.

# Parameters

`threshold_map`  
A string containing the name of the threshold dither map to use

`channel`  
Provide any channel constant that is valid for your channel mode. To apply to more than one channel, combine channeltype constants using bitwise operators. Refer to this list of [channel constants](#imagick.constants.channel).

# Return Values

# Errors/Exceptions

# Examples

<div class="example">

<div class="title">

`Imagick::orderedPosterizeImage`

</div>

```
      
<?php
function orderedPosterizeImage($imagePath, $orderedPosterizeType) {
    $imagick = new \Imagick(realpath($imagePath));
    
  
    $imagick->orderedPosterizeImage($orderedPosterizeType);
    $imagick->setImageFormat('png');
    
    header("Content-Type: image/png");
    echo $imagick->getImageBlob();
}

//orderedPosterizeImage($imagePath, 'o4x4,3,3');
//orderedPosterizeImage($imagePath, 'o8x8,6,6');
orderedPosterizeImage($imagePath, 'h8x8a');





?>

      
```

</div>
