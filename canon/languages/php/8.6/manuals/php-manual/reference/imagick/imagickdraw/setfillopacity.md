<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagickdraw/setfillopacity.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ImagickDraw::setFillOpacity

Sets the opacity to use when drawing using the fill color or fill texture

# Description

    bool ImagickDraw::setFillOpacity(float $opacity)

Sets the opacity to use when drawing using the fill color or fill texture. Fully opaque is 1.0.

# Parameters

`opacity`  
the fill opacity

# Return Values

# Examples

<div class="example">

<div class="title">

`ImagickDraw::setFillOpacity`

</div>

```
      
<?php
function setFillOpacity($strokeColor, $fillColor, $backgroundColor) {

    $draw = new \ImagickDraw();

    $draw->setStrokeColor($strokeColor);
    $draw->setFillColor($fillColor);
    $draw->setStrokeOpacity(1);
    $draw->setStrokeWidth(2);

    $draw->rectangle(100, 200, 200, 300);

    $draw->setFillOpacity(0.4);
    $draw->rectangle(300, 200, 400, 300);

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
