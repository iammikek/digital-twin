<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagick/mattefloodfillimage.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Imagick::matteFloodfillImage

Changes the transparency value of a color

# Description

    bool Imagick::matteFloodfillImage(float $alpha, float $fuzz, mixed $bordercolor, int $x, int $y)

Changes the transparency value of any pixel that matches target and is an immediate neighbor. If the method `FillToBorderMethod` is specified, the transparency value is changed for any neighbor pixel that does not match the bordercolor member of image.

# Parameters

`alpha`  
The level of transparency: 1.0 is fully opaque and 0.0 is fully transparent.

`fuzz`  
The fuzz member of image defines how much tolerance is acceptable to consider two colors as the same.

`bordercolor`  
An `ImagickPixel` object or string representing the border color.

`x`  
The starting x coordinate of the operation.

`y`  
The starting y coordinate of the operation.

# Return Values

# Errors/Exceptions

# Changelog

| Version | Description |
|----|----|
| PECL imagick 2.1.0 | Now allows a string representing the color as the third parameter. Previous versions allow only an `ImagickPixel` object. |
