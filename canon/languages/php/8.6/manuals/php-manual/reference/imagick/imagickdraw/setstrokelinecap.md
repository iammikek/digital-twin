<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagickdraw/setstrokelinecap.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ImagickDraw::setStrokeLineCap

Specifies the shape to be used at the end of open subpaths when they are stroked

# Description

    bool ImagickDraw::setStrokeLineCap(int $linecap)

Specifies the shape to be used at the end of open subpaths when they are stroked.

# Parameters

`linecap`  
One of the [LINECAP](#imagick.constants.linecap) constant (`imagick::LINECAP_*`).

# Return Values

# Examples

<div class="example">

<div class="title">

`ImagickDraw::setStrokeLineCap` example

</div>

```
      
<?php
function setStrokeLineCap($strokeColor, $fillColor, $backgroundColor) {

    $draw = new \ImagickDraw();
    $draw->setStrokeColor($strokeColor);
    $draw->setFillColor($fillColor);
    $draw->setStrokeWidth(25);

    $lineTypes = [\Imagick::LINECAP_BUTT, \Imagick::LINECAP_ROUND, \Imagick::LINECAP_SQUARE,];

    $offset = 0;

    foreach ($lineTypes as $lineType) {
        $draw->setStrokeLineCap($lineType);
        $draw->line(50 + $offset, 50, 50 + $offset, 250);
        $offset += 50;
    }

    $imagick = new \Imagick();
    $imagick->newImage(300, 300, $backgroundColor);
    $imagick->setImageFormat("png");
    $imagick->drawImage($draw);

    header("Content-Type: image/png");
    echo $imagick->getImageBlob();
}

?>

      
```

</div>
