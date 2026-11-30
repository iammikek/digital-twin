<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagick/setpointsize.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Imagick::setPointSize

Sets point size

# Description

    bool Imagick::setPointSize(float $point_size)

Sets object's point size property. This method can be used for example to set font size for caption: pseudo-format.

# Parameters

`point_size`  
Point size

# Return Values

# Examples

<div class="example">

<div class="title">

A `Imagick::setPointSize` example

</div>

Example of using Imagick::setPointSize

```
<?php
/* Create new imagick object */
$im = new Imagick();

/* Set the font for the object */
$im->setFont("example.ttf");

/* Set the point size */
$im->setPointSize(12);

/* Create new caption */
$im->newPseudoImage(100, 100, "caption:Hello");

/* Do something with the image */
?>

    
```

</div>

# See Also

`Imagick::getPointSize`
