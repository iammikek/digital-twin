<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagick/resizeimage.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Imagick::resizeImage

Scales an image

# Description

    bool Imagick::resizeImage(int $columns, int $rows, int $filter, float $blur, [bool $bestfit = false], [bool $legacy = false])

Scales an image to the desired dimensions with a [filter](#imagick.constants.filters).

# Parameters

`columns`  
Width of the image

`rows`  
Height of the image

`filter`  
Refer to the list of [filter constants](#imagick.constants.filters).

`blur`  
The blur factor where \> 1 is blurry, \< 1 is sharp.

`bestfit`  
Optional `bool` parameter. If set to true, the image is resized to fit within the given dimensions while preserving the aspect ratio.

`legacy`  
Optional `bool` parameter. If set to true, the calculations are done with the small rounding bug that existed in Imagick before 3.4.0. If set to false, the calculations should produce the same results as the ImageMagick command-line tools.

# Return Values

# Changelog

| Version | Description |
|----|----|
| PECL imagick 2.1.0 | Added optional fit parameter. This method now supports proportional scaling. Pass zero as either parameter for proportional scaling. |
| PECL imagick 3.4.0 | Added the `legacy` parameter. |

# Examples

<div class="example">

<div class="title">

`Imagick::resizeImage`

</div>

```
      
<?php
function resizeImage($imagePath, $width, $height, $filterType, $blur, $bestFit, $cropZoom) {
    //The blur factor where > 1 is blurry, < 1 is sharp.
    $imagick = new \Imagick(realpath($imagePath));

    $imagick->resizeImage($width, $height, $filterType, $blur, $bestFit);

    $cropWidth = $imagick->getImageWidth();
    $cropHeight = $imagick->getImageHeight();

    if ($cropZoom) {
        $newWidth = $cropWidth / 2;
        $newHeight = $cropHeight / 2;

        $imagick->cropimage(
            $newWidth,
            $newHeight,
            ($cropWidth - $newWidth) / 2,
            ($cropHeight - $newHeight) / 2
        );

        $imagick->scaleimage(
            $imagick->getImageWidth() * 4,
            $imagick->getImageHeight() * 4
        );
    }


    header("Content-Type: image/jpg");
    echo $imagick->getImageBlob();
}

?>

      
```

</div>
