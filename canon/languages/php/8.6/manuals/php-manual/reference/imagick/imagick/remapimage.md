<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagick/remapimage.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Imagick::remapImage

Remaps image colors

# Description

    bool Imagick::remapImage(Imagick $replacement, int $DITHER)

Replaces colors an image with those defined by `replacement`. The colors are replaced with the closest possible color.

# Parameters

`replacement`  
An Imagick object containing the replacement colors

`DITHER`  
Refer to this list of [dither method constants](#imagick.constants.dithermethod)

# Return Values

# Errors/Exceptions
