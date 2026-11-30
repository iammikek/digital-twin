<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagick/separateimagechannel.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Imagick::separateImageChannel

Separates a channel from the image

# Description

    bool Imagick::separateImageChannel(int $channel)

Separates a channel from the image and returns a grayscale image. A channel is a particular color component of each pixel in the image.

# Parameters

`channel`  
Which 'channel' to return. For colorspaces other than RGB, you can still use the CHANNEL_RED, CHANNEL_GREEN, CHANNEL_BLUE constants to indicate the 1st, 2nd and 3rd channels.

# Return Values

# Errors/Exceptions

# Examples

<div class="example">

<div class="title">

`Imagick::separateImageChannel`

</div>

```
      
<?php
function separateImageChannel($imagePath, $channel) {
    $imagick = new \Imagick(realpath($imagePath));
    $imagick->separateimagechannel($channel);
    header("Content-Type: image/jpg");
    echo $imagick->getImageBlob();
}

separateImageChannel($imagePath, \Imagick::CHANNEL_GREEN);

?>

      
```

</div>
