<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagick/coalesceimages.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Imagick::coalesceImages

Composites a set of images

# Description

    Imagick Imagick::coalesceImages()

Composites a set of images while respecting any page offsets and disposal methods. GIF, MIFF, and MNG animation sequences typically start with an image background and each subsequent image varies in size and offset. Returns a new Imagick object where each image in the sequence is the same size as the first and composited with the next image in the sequence.

# Parameters

# Return Values

Returns a new Imagick object on success.

# Errors/Exceptions
