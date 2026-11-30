<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagickdraw/translate.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ImagickDraw::translate

Applies a translation to the current coordinate system

# Description

    bool ImagickDraw::translate(float $x, float $y)

Applies a translation to the current coordinate system which moves the coordinate system origin to the specified coordinate.

# Parameters

`x`  
horizontal translation

`y`  
vertical translation

# Return Values

# Examples

<div class="example">

<div class="title">

`ImagickDraw::translate` example

</div>

```
      
<?php
function translate($strokeColor, $fillColor, $backgroundColor, $fillModifiedColor, 
                   $startX, $startY, $endX, $endY, $translateX, $translateY) {

    $draw = new \ImagickDraw();

    $draw->setStrokeColor($strokeColor);
    $draw->setFillColor($fillColor);
    $draw->rectangle($startX, $startY, $endX, $endY);

    $draw->setFillColor($fillModifiedColor);
    $draw->translate($translateX, $translateY);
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
