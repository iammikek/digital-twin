<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagick/paintopaqueimage.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Imagick::paintOpaqueImage

Change any pixel that matches color

# Description

    bool Imagick::paintOpaqueImage(mixed $target, mixed $fill, float $fuzz, [int $channel = Imagick::CHANNEL_DEFAULT])

Changes any pixel that matches color with the color defined by fill.

# Parameters

`target`  
Change this target color to the fill color within the image. An ImagickPixel object or a string representing the target color.

`fill`  
An ImagickPixel object or a string representing the fill color.

`fuzz`  
The fuzz member of image defines how much tolerance is acceptable to consider two colors as the same.

`channel`  
Provide any channel constant that is valid for your channel mode. To apply to more than one channel, combine channeltype constants using bitwise operators. Refer to this list of [channel constants](#imagick.constants.channel).

# Return Values

# Errors/Exceptions

# Changelog

| Version | Description |
|----|----|
| PECL imagick 2.1.0 | Now allows a string representing the color as first and second parameter. Previous versions allow only an ImagickPixel object. |
