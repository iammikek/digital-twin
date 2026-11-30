<!-- Source: PHP Documentation, php/doc-en, reference/gmagick/gmagick/chopimage.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Gmagick::chopimage

Removes a region of an image and trims

# Description

    Gmagick Gmagick::chopimage(int $width, int $height, int $x, int $y)

Removes a region of an image and collapses the image to occupy the removed portion.

# Parameters

`width`  
Width of the chopped area.

`height`  
Height of the chopped area.

`x`  
X origo of the chopped area.

`y`  
Y origo of the chopped area.

# Return Values

The chopped `Gmagick` object.

# Errors/Exceptions
