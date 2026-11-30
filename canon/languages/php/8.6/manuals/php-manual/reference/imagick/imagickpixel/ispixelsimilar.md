<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagickpixel/ispixelsimilar.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ImagickPixel::isPixelSimilar

Check the distance between this color and another

# Description

    bool ImagickPixel::isPixelSimilar(ImagickPixel $color, float $fuzz)

Checks the distance between the color described by this ImagickPixel object and that of the provided object, by plotting their RGB values on the color cube. If the distance between the two points is less than the fuzz value given, the colors are similar. This method replaces [ImagickPixel::isSimilar()](#imagickpixel.issimilar) and correctly normalises the fuzz value to ImageMagick QuantumRange.

# Parameters

`color`  
The ImagickPixel object to compare this object against.

`fuzz`  
The maximum distance within which to consider these colors as similar. The theoretical maximum for this value is the square root of three (1.732).

# Return Values
