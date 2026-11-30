<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagick/painttransparentimage.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Imagick::paintTransparentImage

Changes any pixel that matches color with the color defined by fill

# Description

    bool Imagick::paintTransparentImage(mixed $target, float $alpha, float $fuzz)

Changes any pixel that matches color with the color defined by fill.

# Parameters

`target`  
Change this target color to specified opacity value within the image.

`alpha`  
The level of transparency: 1.0 is fully opaque and 0.0 is fully transparent.

`fuzz`  
The fuzz member of image defines how much tolerance is acceptable to consider two colors as the same.

# Return Values

# Errors/Exceptions

# Changelog

| Version | Description |
|----|----|
| PECL imagick 2.1.0 | Now allows a string representing the color as the first parameter. Previous versions allow only an ImagickPixel object. |
