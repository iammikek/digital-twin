<!-- Source: PHP Documentation, php/doc-en, reference/gmagick/gmagick/separateimagechannel.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Gmagick::separateimagechannel

Separates a channel from the image

# Description

    Gmagick Gmagick::separateimagechannel(int $channel)

Separates a channel from the image and returns a grayscale image. A channel is a particular color component of each pixel in the image.

# Parameters

`channel`  
One of the [Channel](#gmagick.constants.channel) constant (`Gmagick::CHANNEL_*`).

# Return Values

The `Gmagick` object.

# Errors/Exceptions
