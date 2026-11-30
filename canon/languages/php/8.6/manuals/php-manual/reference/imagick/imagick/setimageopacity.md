<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagick/setimageopacity.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Imagick::setImageOpacity

Sets the image opacity level

# Description

    bool Imagick::setImageOpacity(float $opacity)

Sets the image to the specified opacity level. This method operates on all channels, which means that for example opacity value of 0.5 will set all transparent areas to partially opaque. To add transparency to areas that are not already transparent use [Imagick::evaluateImage()](#imagick.evaluateimage)

# Parameters

`opacity`  
The level of transparency: 1.0 is fully opaque and 0.0 is fully transparent.

# Return Values

# Examples

<div class="example">

<div class="title">

A `Imagick::setImageOpacity` example

</div>

An example of using Imagick::setImageOpacity()

```
<?php
/* Create the object */
$image = new Imagick('source.png');

/* Set the opacity */
$image->setImageOpacity(0.7);

/* output the image */
header('Content-type: image/png');
echo $image;

?>

    
```

</div>
