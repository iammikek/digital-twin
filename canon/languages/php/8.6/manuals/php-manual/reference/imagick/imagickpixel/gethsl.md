<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagickpixel/gethsl.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ImagickPixel::getHSL

Returns the normalized HSL color of the ImagickPixel object

# Description

    array ImagickPixel::getHSL()

Returns the normalized HSL color described by the ImagickPixel object, with each of the three values as floating point numbers between 0.0 and 1.0.

# Parameters

# Return Values

Returns the HSL value in an array with the keys "hue", "saturation", and "luminosity". Throws ImagickPixelException on failure.

# Examples

<div class="example">

<div class="title">

Basic `Imagick::getHSL` example

</div>

```
<?php

$color = new ImagickPixel('rgb(90%, 10%, 10%)');

$colorInfo = $color->getHSL();

print_r($colorInfo);

?>

    
```

    Array
    (
        [hue] => 0
        [saturation] => 0.80001220740379
        [luminosity] => 0.50000762951095
    )

        

</div>

# Notes

> [!NOTE]
> Available with ImageMagick library version 6.2.9 and higher.
