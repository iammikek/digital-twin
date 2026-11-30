<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagickdraw/line.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ImagickDraw::line

Draws a line

# Description

    bool ImagickDraw::line(float $start_x, float $start_y, float $end_x, float $end_y)

Draws a line on the image using the current stroke color, stroke opacity, and stroke width.

# Parameters

`start_x`  
starting x coordinate

`start_y`  
starting y coordinate

`end_x`  
ending x coordinate

`end_y`  
ending y coordinate

# Return Values

# Examples

<div class="example">

<div class="title">

`ImagickDraw::line` example

</div>

```
      
<?php
function line($strokeColor, $fillColor, $backgroundColor) {

    $draw = new \ImagickDraw();

    $draw->setStrokeColor($strokeColor);
    $draw->setFillColor($fillColor);

    $draw->setStrokeWidth(2);
    $draw->setFontSize(72);

    $draw->line(125, 70, 100, 50);
    $draw->line(350, 170, 100, 150);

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
