<!-- Source: PHP Documentation, php/doc-en, reference/gmagick/gmagick/resizeimage.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Gmagick::resizeimage

Scales an image

# Description

    Gmagick Gmagick::resizeimage(int $width, int $height, int $filter, float $blur, [bool $fit = false])

Scales an image to the desired dimensions with a filter.

# Parameters

`width`  
The number of columns in the scaled image.

`height`  
The number of rows in the scaled image.

`filter`  
Image filter to use.

`blur`  
The blur factor where larger than 1 is blurry, lesser than 1 is sharp.

# Return Values

The `Gmagick` object.

# Errors/Exceptions
