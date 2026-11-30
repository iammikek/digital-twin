<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagickdraw/setfontsize.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ImagickDraw::setFontSize

Sets the font pointsize to use when annotating with text

# Description

    bool ImagickDraw::setFontSize(float $point_size)

Sets the font pointsize to use when annotating with text.

# Parameters

`point_size`  
the point size

# Return Values

# Examples

<div class="example">

<div class="title">

`ImagickDraw::setFontSize` example

</div>

```
      
<?php
function setFontSize($fillColor, $strokeColor, $backgroundColor) {

    $draw = new \ImagickDraw();

    $draw->setStrokeOpacity(1);
    $draw->setStrokeColor($strokeColor);
    $draw->setFillColor($fillColor);
    $draw->setStrokeWidth(2);
    $draw->setFont("../fonts/Arial.ttf");

    $sizes = [24, 36, 48, 60, 72];

    foreach ($sizes as $size) {
        $draw->setFontSize($size);
        $draw->annotation(50, ($size * $size / 16), "Lorem Ipsum!");
    }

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
