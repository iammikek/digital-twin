<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagick/normalizeimage.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Imagick::normalizeImage

Enhances the contrast of a color image

# Description

    bool Imagick::normalizeImage([int $channel = Imagick::CHANNEL_DEFAULT])

Enhances the contrast of a color image by adjusting the pixels color to span the entire range of colors available.

# Parameters

`channel`  
Provide any channel constant that is valid for your channel mode. To apply to more than one channel, combine channeltype constants using bitwise operators. Refer to this list of [channel constants](#imagick.constants.channel).

# Return Values

# Examples

<div class="example">

<div class="title">

`Imagick::normalizeImage`

</div>

```
      
<?php
function normalizeImage($imagePath, $channel) {
    $imagick = new \Imagick(realpath($imagePath));
    $original = clone $imagick;
    $original->cropimage($original->getImageWidth() / 2, $original->getImageHeight(), 0, 0);
    $imagick->normalizeImage($channel);
    $imagick->compositeimage($original, \Imagick::COMPOSITE_ATOP, 0, 0);
    header("Content-Type: image/jpg");
    echo $imagick->getImageBlob();
}

?>

      
```

</div>
