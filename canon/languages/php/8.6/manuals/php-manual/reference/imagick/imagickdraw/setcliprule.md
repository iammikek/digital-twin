<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagickdraw/setcliprule.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ImagickDraw::setClipRule

Set the polygon fill rule to be used by the clipping path

# Description

    bool ImagickDraw::setClipRule(int $fillrule)

Set the polygon fill rule to be used by the clipping path.

# Parameters

`fillrule`  
One of the [FILLRULE](#imagick.constants.fillrule) constant (`imagick::FILLRULE_*`).

# Return Values

# Examples

<div class="example">

<div class="title">

`ImagickDraw::setClipRule` example

</div>

```
      
<?php
function setClipRule($strokeColor, $fillColor, $backgroundColor) {

    $draw = new \ImagickDraw();

    $draw->setStrokeColor($strokeColor);
    $draw->setFillColor($fillColor);
    $draw->setStrokeOpacity(1);
    $draw->setStrokeWidth(2);
    //\Imagick::FILLRULE_EVENODD
    //\Imagick::FILLRULE_NONZERO

    $clipPathName = 'testClipPath';
    $draw->pushClipPath($clipPathName);
    $draw->setClipRule(\Imagick::FILLRULE_EVENODD);
    $draw->rectangle(0, 0, 300, 500);
    $draw->rectangle(200, 0, 500, 500);
    $draw->popClipPath();
    $draw->setClipPath($clipPathName);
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
