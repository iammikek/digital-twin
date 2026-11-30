<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagick/compareimagechannels.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Imagick::compareImageChannels

Returns the difference in one or more images

# Description

    array Imagick::compareImageChannels(Imagick $image, int $channelType, int $metricType)

Compares one or more images and returns the difference image.

# Parameters

`image`  
Imagick object containing the image to compare.

`channelType`  
Provide any channel constant that is valid for your channel mode. To apply to more than one channel, combine channeltype constants using bitwise operators. Refer to this list of [channel constants](#imagick.constants.channel).

`metricType`  
One of the [metric type constants](#imagick.constants.metric).

# Return Values

Array consisting of `new_wand` and `distortion`.

# Errors/Exceptions
