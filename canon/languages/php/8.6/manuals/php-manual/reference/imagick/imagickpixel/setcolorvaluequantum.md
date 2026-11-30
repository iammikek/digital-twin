<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagickpixel/setcolorvaluequantum.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ImagickPixel::setColorValueQuantum

Sets the quantum value of a color element of the ImagickPixel

# Description

    bool ImagickPixel::setColorValueQuantum(int $color, int $value)

Sets the quantum value of a color element of the ImagickPixel.

# Parameters

`color`  
Which color element to set e.g. \Imagick::COLOR_GREEN.

`value`  
The quantum value to set the color element to. This should be a float if ImageMagick was compiled with HDRI otherwise an int in the range 0 to Imagick::getQuantum().

# Return Values

# Examples

<div class="example">

<div class="title">

`ImagickPixel::setColorValueQuantum`

</div>

```
      
<?php
function setColorValueQuantum() {
    $image = new \Imagick();

    $quantumRange = $image->getQuantumRange();

    $draw = new \ImagickDraw();
    $color = new \ImagickPixel('blue');
    $color->setcolorValueQuantum(\Imagick::COLOR_RED, 128 * $quantumRange['quantumRangeLong'] / 256);

    $draw->setstrokewidth(1.0);
    $draw->setStrokeColor($color);
    $draw->setFillColor($color);
    $draw->rectangle(200, 200, 300, 300);

    $image->newImage(500, 500, "SteelBlue2");
    $image->setImageFormat("png");

    $image->drawImage($draw);

    header("Content-Type: image/png");
    echo $image->getImageBlob();
}

?>

      
```

</div>
