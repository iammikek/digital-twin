<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagick/setimagecolorspace.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Imagick::setImageColorspace

Sets the image colorspace

# Description

    bool Imagick::setImageColorspace(int $colorspace)

Sets the image colorspace. This method should be used when creating new images. To change the colorspace of an existing image, you should use Imagick::transformImageColorspace.

# Parameters

`colorspace`  
One of the [COLORSPACE constants](#imagick.constants.colorspace)

# Return Values

# Errors/Exceptions
