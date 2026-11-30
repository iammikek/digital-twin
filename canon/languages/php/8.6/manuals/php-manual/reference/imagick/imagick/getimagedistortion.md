<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagick/getimagedistortion.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Imagick::getImageDistortion

Compares an image to a reconstructed image

# Description

    float Imagick::getImageDistortion(MagickWand $reference, int $metric)

Compares an image to a reconstructed image and returns the specified distortion metric.

# Parameters

`reference`  
Imagick object to compare to.

`metric`  
One of the [metric type constants](#imagick.constants.metric).

# Return Values

Returns the distortion metric used on the image (or the best guess thereof).

# Errors/Exceptions
