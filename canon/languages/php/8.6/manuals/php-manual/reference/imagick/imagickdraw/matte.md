<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagickdraw/matte.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ImagickDraw::matte

Paints on the image's opacity channel

# Description

    bool ImagickDraw::matte(float $x, float $y, int $paint)

Paints on the image's opacity channel in order to set effected pixels to transparent, to influence the opacity of pixels.

# Parameters

`x`  
x coordinate of the matte

`y`  
y coordinate of the matte

`paint`  
One of the [PAINT](#imagick.constants.paint) constant (`imagick::PAINT_*`).

# Return Values

# Examples

<div class="example">

<div class="title">

`ImagickDraw::matte` example

</div>

```
      
<?php
function matte($strokeColor, $fillColor, $backgroundColor, $paintType) {
    $draw = new \ImagickDraw();

    $draw->setStrokeColor($strokeColor);
    $draw->setFillColor($fillColor);

    $draw->setStrokeWidth(2);
    $draw->setFontSize(72);

    $draw->matte(120, 120, $paintType);    
    $draw->rectangle(100, 100, 300, 200);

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
