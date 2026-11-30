<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagick/contraststretchimage.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Imagick::contrastStretchImage

Enhances the contrast of a color image

# Description

    bool Imagick::contrastStretchImage(float $black_point, float $white_point, [int $channel = Imagick::CHANNEL_DEFAULT])

Enhances the contrast of a color image by adjusting the pixels color to span the entire range of colors available.

# Parameters

`black_point`  
The black point.

`white_point`  
The white point.

`channel`  
Provide any channel constant that is valid for your channel mode. To apply to more than one channel, combine channeltype constants using bitwise operators. `Imagick::CHANNEL_ALL`. Refer to this list of [channel constants](#imagick.constants.channel).

# Return Values
