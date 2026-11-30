<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagickdraw/settextalignment.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ImagickDraw::setTextAlignment

Specifies a text alignment

# Description

    bool ImagickDraw::setTextAlignment(int $align)

Specifies a text alignment to be applied when annotating with text.

# Parameters

`align`  
One of the [ALIGN](#imagick.constants.align) constant (`imagick::ALIGN_*`).

# Return Values

# Examples

<div class="example">

<div class="title">

`ImagickDraw::setTextAlignment` example

</div>

```
      
<?php
function setTextAlignment($strokeColor, $fillColor, $backgroundColor) {
    $draw = new \ImagickDraw();
    $draw->setStrokeColor($strokeColor);
    $draw->setFillColor($fillColor);
    $draw->setStrokeWidth(1);
    $draw->setFontSize(36);

    $draw->setTextAlignment(\Imagick::ALIGN_LEFT);
    $draw->annotation(250, 75, "Lorem Ipsum!");
    $draw->setTextAlignment(\Imagick::ALIGN_CENTER);
    $draw->annotation(250, 150, "Lorem Ipsum!");
    $draw->setTextAlignment(\Imagick::ALIGN_RIGHT);
    $draw->annotation(250, 225, "Lorem Ipsum!");
    $draw->line(250, 0, 250, 500);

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
