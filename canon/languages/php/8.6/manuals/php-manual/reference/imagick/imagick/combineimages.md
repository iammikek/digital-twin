<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagick/combineimages.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Imagick::combineImages

Combines one or more images into a single image

# Description

    Imagick Imagick::combineImages(int $channelType)

Combines one or more images into a single image. The grayscale value of the pixels of each image in the sequence is assigned in order to the specified channels of the combined image. The typical ordering would be image 1 =\> Red, 2 =\> Green, 3 =\> Blue, etc.

# Parameters

`channelType`  
Provide any channel constant that is valid for your channel mode. To apply to more than one channel, combine channeltype constants using bitwise operators. Refer to this list of [channel constants](#imagick.constants.channel).

# Return Values

# Errors/Exceptions
