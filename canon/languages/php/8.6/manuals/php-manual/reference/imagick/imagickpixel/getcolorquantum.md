<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagickpixel/getcolorquantum.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ImagickPixel::getColorQuantum

Returns the color of the pixel in an array as Quantum values

# Description

    array ImagickPixel::getColorQuantum()

Returns the color of the pixel in an array as Quantum values. If ImageMagick was compiled as HDRI these will be floats, otherwise they will be integers.

# Parameters

# Return Values

Returns an array with keys `"r"`, `"g"`, `"b"`, `"a"`.
