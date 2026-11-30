<!-- Source: PHP Documentation, php/doc-en, reference/gmagick/gmagick/gammaimage.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Gmagick::gammaimage

Gamma-corrects an image

# Description

    Gmagick Gmagick::gammaimage(float $gamma)

Gamma-corrects an image. The same image viewed on different devices will have perceptual differences in the way the image's intensities are represented on the screen. Specify individual gamma levels for the red, green, and blue channels, or adjust all three with the gamma parameter. Values typically range from 0.8 to 2.3.

# Parameters

`gamma`  
The amount of gamma-correction.

# Return Values

The gamma corrected `Gmagick` object.

# Errors/Exceptions
