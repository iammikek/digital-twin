<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagickdraw/settextdecoration.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ImagickDraw::setTextDecoration

Specifies a decoration

# Description

    bool ImagickDraw::setTextDecoration(int $decoration)

Specifies a decoration to be applied when annotating with text.

# Parameters

`decoration`  
One of the [DECORATION](#imagick.constants.decoration) constant (`imagick::DECORATION_*`).

# Return Values

# Examples

<div class="example">

<div class="title">

`ImagickDraw::setTextDecoration` example

</div>

```
      
<?php
function setTextDecoration($strokeColor, $fillColor, $backgroundColor, $textDecoration) {

    $draw = new \ImagickDraw();

    $draw->setStrokeColor($strokeColor);
    $draw->setFillColor($fillColor);
    $draw->setStrokeWidth(2);
    $draw->setFontSize(72);
    $draw->setTextDecoration($textDecoration);
    $draw->annotation(50, 75, "Lorem Ipsum!");

    $imagick = new \Imagick();
    $imagick->newImage(500, 200, $backgroundColor);
    $imagick->setImageFormat("png");
    $imagick->drawImage($draw);

    header("Content-Type: image/png");
    echo $imagick->getImageBlob();
}

?>

      
```

</div>
