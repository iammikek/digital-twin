<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagick/getimagechanneldistortion.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Imagick::getImageChannelDistortion

Compares image channels of an image to a reconstructed image

# Description

    float Imagick::getImageChannelDistortion(Imagick $reference, int $channel, int $metric)

Compares one or more image channels of an image to a reconstructed image and returns the specified distortion metric.

# Parameters

`reference`  
Imagick object to compare to.

`channel`  
Provide any channel constant that is valid for your channel mode. To apply to more than one channel, combine channeltype constants using bitwise operators. Refer to this list of [channel constants](#imagick.constants.channel).

`metric`  
One of the [metric type constants](#imagick.constants.metric).

# Return Values

# Errors/Exceptions
