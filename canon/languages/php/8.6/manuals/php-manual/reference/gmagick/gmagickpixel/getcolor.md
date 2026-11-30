<!-- Source: PHP Documentation, php/doc-en, reference/gmagick/gmagickpixel/getcolor.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

GmagickPixel::getcolor

Returns the color

# Description

    mixed GmagickPixel::getcolor([bool $as_array = false], [bool $normalize_array = false])

Returns the color described by the `GmagickPixel` object, as a `string` or an `array`. If the color has an opacity channel set, this is provided as a fourth value in the list.

# Parameters

`as_array`  
`true` to indicate return of `array` instead of `string`.

`normalize_array`  
`true` to normalize the color values.

# Return Values

A `string` or an `array` of channel values, each normalized if `true` is given as `normalize_array`. Throws `GmagickPixelException` on error.
