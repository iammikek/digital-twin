<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagick/roundcorners.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Imagick::roundCorners

Rounds image corners

# Description

    bool Imagick::roundCorners(float $x_rounding, float $y_rounding, [float $stroke_width = 10], [float $displace = 5], [float $size_correction = -6])

Rounds image corners. The first two parameters control the amount of rounding and the three last parameters can be used to fine-tune the rounding process.

# Parameters

`x_rounding`  
x rounding

`y_rounding`  
y rounding

`stroke_width`  
stroke width

`displace`  
image displace

`size_correction`  
size correction

# Return Values

# Examples

<div class="example">

<div class="title">

Using `Imagick::roundCorners`:

</div>

Rounds the image corners

```
<?php

$image = new Imagick();
$image->newPseudoImage(100, 100, "magick:rose");
$image->setImageFormat("png");

$image->roundCorners(5,3);
$image->writeImage("rounded.png");
?>

    
```

</div>
