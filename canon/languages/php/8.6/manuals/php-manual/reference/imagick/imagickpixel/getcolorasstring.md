<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagickpixel/getcolorasstring.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ImagickPixel::getColorAsString

Returns the color as a string

# Description

    string ImagickPixel::getColorAsString()

Returns the color of the ImagickPixel object as a string.

# Parameters

# Return Values

Returns the color of the ImagickPixel object as a string.

# Examples

<div class="example">

<div class="title">

Basic `Imagick::getColorAsString` usage

</div>

```
<?php

//Create an ImagickPixel with the predefined color 'brown'
$color = new ImagickPixel('brown');

$color->setColorValue(Imagick::COLOR_ALPHA, 64 / 256.0);

$colorInfo = $color->getColorAsString();

print_r($colorInfo);
?>

    
```

    rgb(165,42,42)

        

</div>

# Notes

> [!NOTE]
> This function does not return the alpha value of the color in the string.
