<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagickdraw/setstrokewidth.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ImagickDraw::setStrokeWidth

Sets the width of the stroke used to draw object outlines

# Description

    bool ImagickDraw::setStrokeWidth(float $width)

Sets the width of the stroke used to draw object outlines.

# Parameters

`width`  
stroke width

# Return Values

# Examples

<div class="example">

<div class="title">

`ImagickDraw::setStrokeWidth` example

</div>

```
      
<?php
function setStrokeWidth($strokeColor, $fillColor, $backgroundColor) {

    $draw = new \ImagickDraw();

    $draw->setStrokeWidth(1);
    $draw->setStrokeColor($strokeColor);
    $draw->setFillColor($fillColor);
    $draw->line(100, 100, 400, 145);
    $draw->rectangle(100, 200, 225, 350);
    $draw->setStrokeWidth(5);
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
