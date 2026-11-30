<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagickdraw/rotate.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ImagickDraw::rotate

Applies the specified rotation to the current coordinate space

# Description

    bool ImagickDraw::rotate(float $degrees)

Applies the specified rotation to the current coordinate space.

# Parameters

`degrees`  
degrees to rotate.

# Return Values

# Examples

<div class="example">

<div class="title">

`ImagickDraw::rotate` example

</div>

```
      
<?php
function rotate($strokeColor, $fillColor, $backgroundColor, $fillModifiedColor) {
    $draw = new \ImagickDraw();
    $draw->setStrokeColor($strokeColor);
    $draw->setStrokeOpacity(1);
    $draw->setFillColor($fillColor);
    $draw->rectangle(200, 200, 300, 300);
    $draw->setFillColor($fillModifiedColor);
    $draw->rotate(15);
    $draw->rectangle(200, 200, 300, 300);

    $image = new \Imagick();
    $image->newImage(500, 500, $backgroundColor);
    $image->setImageFormat("png");
    $image->drawImage($draw);

    header("Content-Type: image/png");
    echo $image->getImageBlob();
}

?>

      
```

</div>
