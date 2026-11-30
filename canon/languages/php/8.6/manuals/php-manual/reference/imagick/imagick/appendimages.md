<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagick/appendimages.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Imagick::appendImages

Append a set of images

# Description

    Imagick Imagick::appendImages(bool $stack)

Append a set of images into one larger image.

# Parameters

`stack`  
Whether to stack the images vertically. By default (or if `false` is specified) images are stacked left-to-right. If `stack` is `true`, images are stacked top-to-bottom.

# Return Values

Returns Imagick instance on success.

# Errors/Exceptions

# Examples

<div class="example">

<div class="title">

Imagick::appendImages example

</div>

```
<?php

/* Create new imagick object */
$im = new Imagick();

/* create red, green and blue images */
$im->newImage(100, 50, "red");
$im->newImage(100, 50, "green");
$im->newImage(100, 50, "blue");

/* Append the images into one */
$im->resetIterator();
$combined = $im->appendImages(true);

/* Output the image */
$combined->setImageFormat("png");
header("Content-Type: image/png");
echo $combined;
?>

    
```

![Output of example : Imagick::appendImages()](en/reference/imagick/figures/floodfillpaint_intermediate.png)

</div>
