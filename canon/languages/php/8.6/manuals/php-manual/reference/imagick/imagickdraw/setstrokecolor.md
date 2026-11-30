<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagickdraw/setstrokecolor.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ImagickDraw::setStrokeColor

Sets the color used for stroking object outlines

# Description

    bool ImagickDraw::setStrokeColor(ImagickPixel $color)

Sets the color used for stroking object outlines.

# Parameters

`color`  
the stroke color

# Return Values

# Examples

<div class="example">

<div class="title">

`ImagickDraw::setStrokeColor` example

</div>

```
      
<?php
function setStrokeColor($strokeColor, $fillColor, $backgroundColor) {

    $draw = new \ImagickDraw();

    $draw->setStrokeColor($strokeColor);
    $draw->setFillColor($fillColor);

    $draw->setStrokeWidth(5);

    $draw->line(100, 100, 400, 145);
    $draw->rectangle(100, 200, 225, 350);

    $draw->setStrokeOpacity(0.1);
    $draw->line(100, 120, 400, 165);
    $draw->rectangle(275, 200, 400, 350);

    $image = new \Imagick();
    $image->newImage(500, 400, $backgroundColor);
    $image->setImageFormat("png");

    $image->drawImage($draw);

    header("Content-Type: image/png");
    echo $image->getImageBlob();
}

?>

      
```

</div>
