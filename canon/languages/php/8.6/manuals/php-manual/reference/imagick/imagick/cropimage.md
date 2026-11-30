<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagick/cropimage.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Imagick::cropImage

Extracts a region of the image

# Description

    bool Imagick::cropImage(int $width, int $height, int $x, int $y)

Extracts a region of the image.

# Parameters

`width`  
The width of the crop

`height`  
The height of the crop

`x`  
The X coordinate of the cropped region's top left corner

`y`  
The Y coordinate of the cropped region's top left corner

# Return Values

# Errors/Exceptions

# Examples

<div class="example">

<div class="title">

`Imagick::cropImage`

</div>

```
      
<?php
function cropImage($imagePath, $startX, $startY, $width, $height) {
    $imagick = new \Imagick(realpath($imagePath));
    $imagick->cropImage($width, $height, $startX, $startY);
    header("Content-Type: image/jpg");
    echo $imagick->getImageBlob();
}

?>

      
```

</div>
