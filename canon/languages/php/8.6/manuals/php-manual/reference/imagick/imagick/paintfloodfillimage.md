<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagick/paintfloodfillimage.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Imagick::paintFloodfillImage

Changes the color value of any pixel that matches target

# Description

    bool Imagick::paintFloodfillImage(mixed $fill, float $fuzz, mixed $bordercolor, int $x, int $y, [int $channel = Imagick::CHANNEL_DEFAULT])

Changes the color value of any pixel that matches target and is an immediate neighbor. As of ImageMagick 6.3.8 this method has been deprecated and `Imagick::floodfillPaintImage` should be used instead.

# Parameters

`fill`  
ImagickPixel object or a string containing the fill color

`fuzz`  
The amount of fuzz. For example, set fuzz to 10 and the color red at intensities of 100 and 102 respectively are now interpreted as the same color for the purposes of the floodfill.

`bordercolor`  
ImagickPixel object or a string containing the border color

`x`  
X start position of the floodfill

`y`  
Y start position of the floodfill

`channel`  

# Return Values
