<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagickdraw/skewx.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ImagickDraw::skewX

Skews the current coordinate system in the horizontal direction

# Description

    bool ImagickDraw::skewX(float $degrees)

Skews the current coordinate system in the horizontal direction.

# Parameters

`degrees`  
degrees to skew

# Return Values

# Examples

<div class="example">

<div class="title">

`ImagickDraw::skewX` example

</div>

```
      
<?php
function skewX($strokeColor, $fillColor, $backgroundColor, $fillModifiedColor, 
               $startX, $startY, $endX, $endY, $skew) {

    $draw = new \ImagickDraw();

    $draw->setStrokeColor($strokeColor);
    $draw->setStrokeWidth(2);
    $draw->setFillColor($fillColor);
    $draw->rectangle($startX, $startY, $endX, $endY);
    $draw->setFillColor($fillModifiedColor);
    $draw->skewX($skew);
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
