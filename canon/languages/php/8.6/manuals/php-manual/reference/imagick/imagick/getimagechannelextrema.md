<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagick/getimagechannelextrema.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Imagick::getImageChannelExtrema

Gets the extrema for one or more image channels

# Description

    array Imagick::getImageChannelExtrema(int $channel)

Gets the extrema for one or more image channels. Return value is an associative array with the keys "minima" and "maxima".

# Parameters

`channel`  
Provide any channel constant that is valid for your channel mode. To apply to more than one channel, combine channeltype constants using bitwise operators. Refer to this list of [channel constants](#imagick.constants.channel).

# Return Values

# Errors/Exceptions
