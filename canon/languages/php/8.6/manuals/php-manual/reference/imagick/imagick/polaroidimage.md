<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagick/polaroidimage.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Imagick::polaroidImage

Simulates a Polaroid picture

# Description

    bool Imagick::polaroidImage(ImagickDraw $properties, float $angle)

Simulates a Polaroid picture.

# Parameters

`properties`  
The polaroid properties

`angle`  
The polaroid angle

# Return Values

# Examples

<div class="example">

<div class="title">

A `Imagick::polaroidImage` example

</div>

An example of using Imagick::polaroidImage()

```
<?php
/* Create the object */
$image = new Imagick('source.png');

/* Set the opacity */
$image->polaroidImage(new ImagickDraw(), 25);

/* output the image */
header('Content-type: image/png');
echo $image;

?>

    
```

</div>
