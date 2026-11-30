<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagick/thumbnailimage.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Imagick::thumbnailImage

Changes the size of an image

# Description

    bool Imagick::thumbnailImage(int $columns, int $rows, [bool $bestfit = false], [bool $fill = false], [bool $legacy = false])

Changes the size of an image to the given dimensions and removes any associated profiles. The goal is to produce small, low cost thumbnail images suited for display on the Web. If `true` is given as a third parameter then columns and rows parameters are used as maximums for each side. Both sides will be scaled down until they match or are smaller than the parameter given for the side.

# Parameters

`columns`  
Image width

`rows`  
Image height

`bestfit`  
Whether to force maximum values

`fill`  
If the image does not fill the box completely then the box is filled with image's background color.

`legacy`  
Round the smaller dimension down instead to the closest integer.

# Return Values

# Errors/Exceptions

# Examples

<div class="example">

<div class="title">

`Imagick::thumbnailImage`

</div>

```
      
<?php
function thumbnailImage($imagePath) {
    $imagick = new \Imagick(realpath($imagePath));
    $imagick->setbackgroundcolor('rgb(64, 64, 64)');
    $imagick->thumbnailImage(100, 100, true, true);
    header("Content-Type: image/jpg");
    echo $imagick->getImageBlob();
}

?>

      
```

</div>
