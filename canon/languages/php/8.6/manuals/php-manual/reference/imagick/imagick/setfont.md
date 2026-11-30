<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagick/setfont.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Imagick::setFont

Sets font

# Description

    bool Imagick::setFont(string $font)

Sets object's font property. This method can be used for example to set font for caption: pseudo-format. The font needs to be configured in ImageMagick configuration or a file by the name of `font` must exist. This method should not be confused with `ImagickDraw::setFont` which sets the font for a specific ImagickDraw object.

# Parameters

`font`  
Font name or a filename

# Return Values

# Examples

<div class="example">

<div class="title">

A `Imagick::setFont` example

</div>

Example of using Imagick::setFont

```
<?php
/* Create new imagick object */
$im = new Imagick();

/* Set the font for the object */
$im->setFont("example.ttf");

/* Create new caption */
$im->newPseudoImage(100, 100, "caption:Hello");

/* Do something with the image */
?>

    
```

</div>

# See Also

`Imagick::getFont`, `ImagickDraw::setFont`, `ImagickDraw::getFont`
