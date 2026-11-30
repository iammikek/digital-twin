<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagick/adaptiveresizeimage.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Imagick::adaptiveResizeImage

Adaptively resize image with data dependent triangulation

# Description

    bool Imagick::adaptiveResizeImage(int $columns, int $rows, [bool $bestfit = false], [bool $legacy = false])

Adaptively resize image with data-dependent triangulation. Avoids blurring across sharp color changes. Most useful when used to shrink images slightly to a slightly smaller "web size"; may not look good when a full-sized image is adaptively resized to a thumbnail.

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
| PECL imagick 2.1.0 | Added optional fit parameter. |
| PECL imagick 2.1.0 | This method now supports proportional scaling. Pass zero as either parameter for proportional scaling. |
| PECL imagick 3.4.0 | Added the `legacy` parameter. |

# Examples

<div class="example">

<div class="title">

Using `Imagick::adaptiveResizeImage`

</div>

Resize an image to a standard size for the web. This method works best when resizing to a size only slightly smaller than the previous image size.

```
<?php
header('Content-type: image/jpeg');

$image = new Imagick('image.jpg');
$image->adaptiveResizeImage(1024,768);

echo $image;
?>

    
```

</div>

# See Also

`Imagick::chopImage`, `Imagick::cropImage`, `Imagick::magnifyImage`, `Imagick::minifyImage`, `Imagick::resizeImage`, `Imagick::scaleImage`, `Imagick::shaveImage`, `Imagick::thumbnailImage`, `Imagick::trimImage`
