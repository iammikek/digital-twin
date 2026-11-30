<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagick/clutimage.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Imagick::clutImage

Replaces colors in the image

# Description

    bool Imagick::clutImage(Imagick $lookup_table, [int $channel = Imagick::CHANNEL_DEFAULT])

Replaces colors in the image from a color lookup table. Optional second parameter to replace colors in a specific channel.

# Parameters

`lookup_table`  
Imagick object containing the color lookup table

`channel`  
The [Channeltype](#imagick.constants.channel) constant. When not supplied, default channels are replaced.

# Return Values

# Examples

<div class="example">

<div class="title">

Using `Imagick::clutImage`:

</div>

Replace colors in the image from a color lookup table.

```
<?php
$image = new Imagick('test.jpg');
$clut = new Imagick();
$clut->newImage(1, 1, new ImagickPixel('black'));
$image->clutImage($clut);
$image->writeImage('test_out.jpg');
?>

    
```

</div>

# See Also

`Imagick::adaptiveBlurImage`, `Imagick::motionBlurImage`, `Imagick::radialBlurImage`
