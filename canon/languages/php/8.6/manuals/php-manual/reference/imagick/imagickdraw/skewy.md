<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagickdraw/skewy.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ImagickDraw::skewY

Skews the current coordinate system in the vertical direction

# Description

    bool ImagickDraw::skewY(float $degrees)

Skews the current coordinate system in the vertical direction.

# Parameters

`degrees`  
degrees to skew

# Return Values

# Examples

<div class="example">

<div class="title">

`ImagickDraw::skewY` example

</div>

```
      
<?php
function skewY($strokeColor, $fillColor, $backgroundColor, $fillModifiedColor, 
               $startX, $startY, $endX, $endY, $skew) {

    $draw = new \ImagickDraw();

    $draw->setStrokeColor($strokeColor);
    $draw->setStrokeWidth(2);
    $draw->setFillColor($fillColor);
    $draw->rectangle($startX, $startY, $endX, $endY);
    $draw->setFillColor($fillModifiedColor);
    $draw->skewY($skew);
    $draw->rectangle($startX, $startY, $endX, $endY);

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
