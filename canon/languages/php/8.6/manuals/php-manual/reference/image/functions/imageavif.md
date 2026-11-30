<!-- Source: PHP Documentation, php/doc-en, reference/image/functions/imageavif.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

imageavif

# Description

    bool imageavif(GdImage $image, [resource $file = null], [int $quality = -1], [int $speed = -1])

Outputs or saves a AVIF Raster image from the given `image`.

# Parameters

`file`  

`quality`  
`quality` is optional, and ranges from 0 (worst quality, smaller file) to 100 (best quality, larger file). If `-1` is provided, the default value `52` is used.

`speed`  
`speed` is optional, and ranges from 0 (slow, smaller file) to 10 (fast, larger file). If `-1` is provided, the default value `6` is used.

# Return Values

# Errors/Exceptions

Throws a `ValueError` if `quality` or `speed` is invalid.

# Changelog

| Version | Description                                                   |
|---------|---------------------------------------------------------------|
| 8.4.0   | Now throws a `ValueError` if `quality` or `speed` is invalid. |

# See Also

imagepng

imagewbmp

imagejpeg

imagetypes
