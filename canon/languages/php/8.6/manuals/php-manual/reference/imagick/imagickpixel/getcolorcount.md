<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagickpixel/getcolorcount.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ImagickPixel::getColorCount

Returns the color count associated with this color

# Description

    int ImagickPixel::getColorCount()

Returns the color count associated with this color.

The color count is the number of pixels in the image that have the same color as this ImagickPixel.

ImagickPixel::getColorCount appears to only work for ImagickPixel objects created through Imagick::getImageHistogram()

# Parameters

# Return Values

Returns the color count as an integer on success, throws ImagickPixelException on failure.

# Examples

<div class="example">

<div class="title">

ImagickPixel `getColorCount`

</div>

```
      
<?php
    $imagick = new \Imagick();
    $imagick->newPseudoImage(640, 480, "magick:logo");
    $histogramElements = $imagick->getImageHistogram();
    $lastColor = array_pop($histogramElements);
    echo "Last pixel color count is: ".$lastColor->getColorCount();
?>

      
```

The output for this will be similar to:

```
Last pixel color count is: 256244

    
```

</div>
