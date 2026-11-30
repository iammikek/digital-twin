<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagick/getimagechannelmean.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Imagick::getImageChannelMean

Gets the mean and standard deviation

# Description

    array Imagick::getImageChannelMean(int $channel)

Gets the mean and standard deviation of one or more image channels.

# Parameters

`channel`  
Provide any channel constant that is valid for your channel mode. To apply to more than one channel, combine channeltype constants using bitwise operators. Refer to this list of [channel constants](#imagick.constants.channel).

# Return Values

Returns an array with `"mean"` and `"standardDeviation"` members.

# Errors/Exceptions
