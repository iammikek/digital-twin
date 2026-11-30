<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagickpixel/getcolorvaluequantum.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ImagickPixel::getColorValueQuantum

Gets the quantum value of a color in the ImagickPixel

# Description

    int ImagickPixel::getColorValueQuantum(int $color)

Gets the quantum value of a color in the ImagickPixel. Return value is a float if ImageMagick was compiled with HDRI, otherwise an integer.

# Parameters

# Return Values

The quantum value of the color element. Float if ImageMagick was compiled with HDRI, otherwise an int.

# Examples

<div class="example">

<div class="title">

`ImagickPixel::getColorValueQuantum`

</div>

```
      
<?php
        $color = new \ImagickPixel('rgb(128, 5, 255)');
        $colorRed = $color->getColorValueQuantum(\Imagick::COLOR_RED);
        $colorGreen = $color->getColorValueQuantum(\Imagick::COLOR_GREEN);
        $colorBlue = $color->getColorValueQuantum(\Imagick::COLOR_BLUE);
        $colorAlpha = $color->getColorValueQuantum(\Imagick::COLOR_ALPHA);

        printf(
            "Red: %s Green: %s  Blue %s Alpha: %s",
            $colorRed,
            $colorGreen,
            $colorBlue,
            $colorAlpha
        );

?>

      
```

</div>
