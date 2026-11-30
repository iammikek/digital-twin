<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagickdraw/settextundercolor.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ImagickDraw::setTextUnderColor

Specifies the color of a background rectangle

# Description

    bool ImagickDraw::setTextUnderColor(ImagickPixel $under_color)

Specifies the color of a background rectangle to place under text annotations.

# Parameters

`under_color`  
the under color

# Return Values

# Examples

<div class="example">

<div class="title">

`ImagickDraw::setTextUnderColor` example

</div>

```
      
<?php
function setTextUnderColor($strokeColor, $fillColor, $backgroundColor, $textUnderColor) {
    $draw = new \ImagickDraw();

    $draw->setStrokeColor($strokeColor);
    $draw->setFillColor($fillColor);
    $draw->setStrokeWidth(2);
    $draw->setFontSize(72);
    $draw->annotation(50, 75, "Lorem Ipsum!");
    $draw->setTextUnderColor($textUnderColor);
    $draw->annotation(50, 175, "Lorem Ipsum!");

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
