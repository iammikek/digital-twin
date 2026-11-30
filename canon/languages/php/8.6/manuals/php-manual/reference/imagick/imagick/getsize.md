<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagick/getsize.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Imagick::getSize

Returns the size associated with the Imagick object

# Description

    array Imagick::getSize()

Get the size in pixels associated with the Imagick object, previously set by `Imagick::setSize`.

> [!NOTE]
> This method just returns the size that was set using `Imagick::setSize`. If you want to get the actual width / height of the image, use `Imagick::getImageWidth` and `Imagick::getImageHeight`.

# Parameters

# Return Values

Returns the size associated with the Imagick object as an array with the keys "columns" and "rows".

# Examples

<div class="example">

<div class="title">

Getting the size of a raw RGB image set at 200x400, after scaling to 400x800 (compared to width / height)

</div>

```
<?php
//Set size first and then load the raw image
$img = new Imagick();
$img->setSize(200, 400);
$img->readImage("image.rgb");

$img->scaleImage(400, 800);

$size = $img->getSize();
print_r($size);

echo $img->getImageWidth()."x".$img->getImageHeight();
?>

    
```

    Array
    (
        [columns] => 200
        [rows] => 400
    )
    400x800

        

</div>
