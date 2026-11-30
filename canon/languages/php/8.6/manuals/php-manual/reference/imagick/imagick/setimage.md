<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagick/setimage.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Imagick::setImage

Replaces image in the object

# Description

    bool Imagick::setImage(Imagick $replace)

Replaces the current image sequence with the image from replace object.

# Parameters

`replace`  
The replace Imagick object

# Return Values

# Errors/Exceptions

# Examples

<div class="example">

<div class="title">

A `Imagick::setImage` example

</div>

An example of using Imagick::setImage()

```
<?php
/* Create the objects */
$image = new Imagick('source.jpg');
$replace = new Imagick('replace.jpg');

/* source.jpg is replaced with replace.jpg */
$image->setImage($replace);

/* output the image */
header('Content-type: image/jpeg');
echo $image;

?>

    
```

</div>
