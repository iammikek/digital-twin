<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagick/opaquepaintimage.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Imagick::opaquePaintImage

Changes the color value of any pixel that matches target

# Description

    bool Imagick::opaquePaintImage(mixed $target, mixed $fill, float $fuzz, bool $invert, [int $channel = Imagick::CHANNEL_DEFAULT])

Changes any pixel that matches color with the color defined by fill.

# Parameters

`target`  
ImagickPixel object or a string containing the color to change

`fill`  
The replacement color

`fuzz`  

`invert`  
If `true` paints any pixel that does not match the target color.

`channel`  

# Return Values
