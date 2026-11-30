<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagick/getimagechanneldistortions.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Imagick::getImageChannelDistortions

Gets channel distortions

# Description

    float Imagick::getImageChannelDistortions(Imagick $reference, int $metric, [int $channel = Imagick::CHANNEL_DEFAULT])

Compares one or more image channels of an image to a reconstructed image and returns the specified distortion metrics

# Parameters

`reference`  
Imagick object containing the reference image

`metric`  
Refer to this list of [metric type constants](#imagick.constants.metric).

`channel`  

# Return Values

Returns a `float` describing the channel distortion.

# Errors/Exceptions
