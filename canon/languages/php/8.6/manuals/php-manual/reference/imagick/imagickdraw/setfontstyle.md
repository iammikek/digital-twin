<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagickdraw/setfontstyle.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ImagickDraw::setFontStyle

Sets the font style to use when annotating with text

# Description

    bool ImagickDraw::setFontStyle(int $style)

Sets the font style to use when annotating with text. The AnyStyle enumeration acts as a wild-card "don't care" option.

# Parameters

`style`  
One of the [STYLE](#imagick.constants.styles) constant (`imagick::STYLE_*`).

# Return Values

# Examples

<div class="example">

<div class="title">

`ImagickDraw::setFontStyle` example

</div>

```
      
<?php
function setFontStyle($fillColor, $strokeColor, $backgroundColor) {
    $draw = new \ImagickDraw();
    $draw->setStrokeColor($strokeColor);
    $draw->setFillColor($fillColor);
    $draw->setStrokeWidth(1);
    $draw->setFontSize(36);
    $draw->setFontStyle(\Imagick::STYLE_NORMAL);
    $draw->annotation(50, 50, "Lorem Ipsum!");

    $draw->setFontStyle(\Imagick::STYLE_ITALIC);
    $draw->annotation(50, 100, "Lorem Ipsum!");

    $draw->setFontStyle(\Imagick::STYLE_OBLIQUE);
    $draw->annotation(50, 150, "Lorem Ipsum!");

    $imagick = new \Imagick();
    $imagick->newImage(350, 300, $backgroundColor);
    $imagick->setImageFormat("png");
    $imagick->drawImage($draw);

    header("Content-Type: image/png");
    echo $imagick->getImageBlob();
}

?>

      
```

</div>
