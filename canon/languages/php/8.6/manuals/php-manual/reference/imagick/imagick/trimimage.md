<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagick/trimimage.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Imagick::trimImage

Remove edges from the image

# Description

    bool Imagick::trimImage(float $fuzz)

Remove edges that are the background color from the image.

# Parameters

`fuzz`  
By default target must match a particular pixel color exactly. However, in many cases two colors may differ by a small amount. The fuzz member of image defines how much tolerance is acceptable to consider two colors as the same. This parameter represents the variation on the quantum range.

# Return Values

# Errors/Exceptions

# Examples

<div class="example">

<div class="title">

Using `Imagick::trimImage`:

</div>

Trim an image, then display to the browser.

```
<?php
/* Create the object and read the image in */
$im = new Imagick("image.jpg");

/* Trim the image. */
$im->trimImage(0);

/* Output the image */
header("Content-Type: image/" . $im->getImageFormat());
echo $im;
?>

    
```

</div>

# See Also

`Imagick::getQuantumDepth`, `Imagick::getQuantumRange`, `imagecropauto`
