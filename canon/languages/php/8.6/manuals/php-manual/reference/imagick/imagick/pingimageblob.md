<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagick/pingimageblob.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Imagick::pingImageBlob

Quickly fetch attributes

# Description

    bool Imagick::pingImageBlob(string $image)

This method can be used to query image width, height, size, and format without reading the whole image to memory.

# Parameters

`image`  
A string containing the image.

# Return Values

# Examples

<div class="example">

<div class="title">

Using `Imagick::pingImageBlob`

</div>

Pinging an image from a string

```
<?php
/* read image contents */
$image = file_get_contents("test.jpg");

/* create new imagick object */
$im = new Imagick();

/* pass the string to the imagick object */
$im->pingImageBlob($image);

/* output image width and height */
echo $im->getImageWidth() . 'x' . $im->getImageHeight();
?>

    
```

</div>

# See Also

`Imagick::pingImage`, `Imagick::pingImageFile`, `Imagick::readImage`, `Imagick::readImageBlob`, `Imagick::readImageFile`
