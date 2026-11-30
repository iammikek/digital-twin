<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagickdraw/point.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ImagickDraw::point

Draws a point

# Description

    bool ImagickDraw::point(float $x, float $y)

Draws a point using the current stroke color and stroke thickness at the specified coordinates.

# Parameters

`x`  
point's x coordinate

`y`  
point's y coordinate

# Return Values

# Examples

<div class="example">

<div class="title">

`ImagickDraw::point` example

</div>

```
      
<?php
function point($fillColor, $backgroundColor) {

    $draw = new \ImagickDraw();

    $draw->setFillColor($fillColor);

    for ($x = 0; $x < 10000; $x++) {
        $draw->point(rand(0, 500), rand(0, 500));
    }

    $imagick = new \Imagick();
    $imagick->newImage(500, 500, $backgroundColor);
    $imagick->setImageFormat("png");
    $imagick->drawImage($draw);

    header("Content-Type: image/png");
    echo $imagick->getImageBlob();
}

?>

      
```

</div>
