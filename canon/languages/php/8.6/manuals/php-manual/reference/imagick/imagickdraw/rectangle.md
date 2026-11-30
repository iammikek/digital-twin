<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagickdraw/rectangle.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ImagickDraw::rectangle

Draws a rectangle

# Description

    bool ImagickDraw::rectangle(float $top_left_x, float $top_left_y, float $bottom_right_x, float $bottom_right_y)

Draws a rectangle given two coordinates and using the current stroke, stroke width, and fill settings.

# Parameters

`top_left_x`  
x coordinate of the top left corner

`top_left_y`  
y coordinate of the top left corner

`bottom_right_x`  
x coordinate of the bottom right corner

`bottom_right_y`  
y coordinate of the bottom right corner

# Return Values

# Examples

<div class="example">

<div class="title">

`ImagickDraw::rectangle` example

</div>

```
      
<?php
function rectangle($strokeColor, $fillColor, $backgroundColor) {
    $draw = new \ImagickDraw();
    $strokeColor = new \ImagickPixel($strokeColor);
    $fillColor = new \ImagickPixel($fillColor);

    $draw->setStrokeColor($strokeColor);
    $draw->setFillColor($fillColor);
    $draw->setStrokeOpacity(1);
    $draw->setStrokeWidth(2);

    $draw->rectangle(200, 200, 300, 300);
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
