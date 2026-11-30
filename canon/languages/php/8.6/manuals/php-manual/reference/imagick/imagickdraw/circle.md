<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagickdraw/circle.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ImagickDraw::circle

Draws a circle

# Description

    bool ImagickDraw::circle(float $origin_x, float $origin_y, float $perimeter_x, float $perimeter_y)

Draws a circle on the image.

# Parameters

`origin_x`  
origin x coordinate

`origin_y`  
origin y coordinate

`perimeter_x`  
perimeter x coordinate

`perimeter_y`  
perimeter y coordinate

# Return Values

# Examples

<div class="example">

<div class="title">

`ImagickDraw::circle` example

</div>

```
      
<?php
function circle($strokeColor, $fillColor, $backgroundColor, $originX, $originY, $endX, $endY) {

    //Create a ImagickDraw object to draw into.
    $draw = new \ImagickDraw();

    $strokeColor = new \ImagickPixel($strokeColor);
    $fillColor = new \ImagickPixel($fillColor);

    $draw->setStrokeOpacity(1);
    $draw->setStrokeColor($strokeColor);
    $draw->setFillColor($fillColor);

    $draw->setStrokeWidth(2);
    $draw->setFontSize(72);

    $draw->circle($originX, $originY, $endX, $endY);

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
