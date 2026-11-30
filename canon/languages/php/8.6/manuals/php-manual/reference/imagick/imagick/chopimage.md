<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagick/chopimage.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Imagick::chopImage

Removes a region of an image and trims

# Description

    bool Imagick::chopImage(int $width, int $height, int $x, int $y)

Removes a region of an image and collapses the image to occupy the removed portion.

# Parameters

`width`  
Width of the chopped area

`height`  
Height of the chopped area

`x`  
X origo of the chopped area

`y`  
Y origo of the chopped area

# Return Values

# Errors/Exceptions

# Examples

<div class="example">

<div class="title">

Using `Imagick::chopImage`:

</div>

Example of using Imagick::chopImage

```
<?php
/* Create some objects */
$image = new Imagick();
$pixel = new ImagickPixel( 'gray' );

/* New image */
$image->newImage(400, 200, $pixel);

/* Chop image */
$image->chopImage(200, 200, 0, 0);

/* Give image a format */
$image->setImageFormat('png');

/* Output the image with headers */
header('Content-type: image/png');
echo $image;

?>

    
```

</div>

# See Also

`Imagick::cropImage`
