<!-- Source: PHP Documentation, php/doc-en, reference/gmagick/gmagick/setsize.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Gmagick::setsize

Sets the size of the Gmagick object

# Description

    Gmagick Gmagick::setsize(int $columns, int $rows)

Sets the size of the Gmagick object. Set it before you read a raw image format such as `Gmagick::COLORSPACE_RGB`, `Gmagick::COLORSPACE_GRAY`, or `Gmagick::COLORSPACE_CMYK`.

# Parameters

`columns`  
The width in pixels.

`rows`  
The height in pixels.

# Return Values

The `Gmagick` object.

# Errors/Exceptions
