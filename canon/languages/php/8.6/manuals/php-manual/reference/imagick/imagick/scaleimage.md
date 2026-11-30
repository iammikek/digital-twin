<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagick/scaleimage.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Imagick::scaleImage

Scales the size of an image

# Description

    bool Imagick::scaleImage(int $columns, int $rows, [bool $bestfit = false], [bool $legacy = false])

Scales the size of an image to the given dimensions. The other parameter will be calculated if 0 is passed as either param.

# Parameters

`columns`  
The number of columns in the scaled image.

`rows`  
The number of rows in the scaled image.

`bestfit`  
Whether to fit the image within the given dimensions while preserving the aspect ratio.

`legacy`  
Optional `bool` parameter. If set to true, the calculations are done with the small rounding bug that existed in Imagick before 3.4.0. If set to false, the calculations should produce the same results as the ImageMagick command-line tools.

# Return Values

# Errors/Exceptions

# Changelog

| Version | Description |
|----|----|
| PECL imagick 2.1.0 | Added optional fit parameter. This method now supports proportional scaling. Pass zero as either parameter for proportional scaling. |
| PECL imagick 3.4.0 | Added the `legacy` parameter. |

# Examples

<div class="example">

<div class="title">

`Imagick::scaleImage`

</div>

```
      
<?php
function scaleImage($imagePath) {
    $imagick = new \Imagick(realpath($imagePath));
    $imagick->scaleImage(150, 150, true);
    header("Content-Type: image/jpg");
    echo $imagick->getImageBlob();
}

?>

      
```

</div>
