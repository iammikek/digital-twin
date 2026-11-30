<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagickdraw/setfillcolor.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ImagickDraw::setFillColor

Sets the fill color to be used for drawing filled objects

# Description

    bool ImagickDraw::setFillColor(ImagickPixel $fill_color)

Sets the fill color to be used for drawing filled objects.

# Parameters

`fill_color`  
ImagickPixel to use to set the color

# Return Values

# Examples

<div class="example">

<div class="title">

`ImagickDraw::setFillColor`

</div>

```
      
<?php
function setFillColor($strokeColor, $fillColor, $backgroundColor) {

    $draw = new \ImagickDraw();

    $draw->setStrokeOpacity(1);
    $draw->setStrokeWidth(1.5);
    $draw->setStrokeColor($strokeColor);
    $draw->setFillColor($fillColor);
    $draw->rectangle(50, 50, 150, 150);

    $draw->setFillColor("rgb(200, 32, 32)");
    $draw->rectangle(200, 50, 300, 150);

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
