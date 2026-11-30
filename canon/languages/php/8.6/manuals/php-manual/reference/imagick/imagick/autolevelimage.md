<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagick/autolevelimage.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Imagick::autoLevelImage

Adjusts the levels of a particular image channel

# Description

    bool Imagick::autoLevelImage([int $channel = Imagick::CHANNEL_DEFAULT])

Adjusts the levels of a particular image channel by scaling the minimum and maximum values to the full quantum range.

# Parameters

`channel`  
Which channel should the auto-levelling should be done on.

# Return Values

# Examples

<div class="example">

<div class="title">

`Imagick::autoLevelImage`

</div>

```
      
<?php
function autoLevelImage($imagePath) {
    $imagick = new \Imagick(realpath($imagePath));
    $imagick->autoLevelImage();
    header("Content-Type: image/jpg");
    echo $imagick->getImageBlob();
}

?>

      
```

</div>
