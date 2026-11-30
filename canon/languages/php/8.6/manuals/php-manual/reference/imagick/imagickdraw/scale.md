<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagickdraw/scale.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ImagickDraw::scale

Adjusts the scaling factor

# Description

    bool ImagickDraw::scale(float $x, float $y)

Adjusts the scaling factor to apply in the horizontal and vertical directions to the current coordinate space.

# Parameters

`x`  
horizontal factor

`y`  
vertical factor

# Return Values

# Examples

<div class="example">

<div class="title">

`ImagickDraw::scale` example

</div>

```
      
<?php
function scale($strokeColor, $fillColor, $backgroundColor, $fillModifiedColor) {

    $draw = new \ImagickDraw();
    $draw->setStrokeColor($strokeColor);
    $draw->setStrokeWidth(4);
    $draw->setFillColor($fillColor);
    $draw->rectangle(200, 200, 300, 300);
    $draw->setFillColor($fillModifiedColor);
    $draw->scale(1.4, 1.4);
    $draw->rectangle(200, 200, 300, 300);

    $image = new \Imagick();
    $image->newImage(500, 500, $backgroundColor);
    $image->setImageFormat("png");
    $image->drawImage($draw);

    header("Content-Type: image/png");
    echo $image->getImageBlob();
}

?>

      
```

</div>
