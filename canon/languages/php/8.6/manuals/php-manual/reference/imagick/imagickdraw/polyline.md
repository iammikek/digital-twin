<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagickdraw/polyline.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ImagickDraw::polyline

Draws a polyline

# Description

    bool ImagickDraw::polyline(array $coordinates)

Draws a polyline using the current stroke, stroke width, and fill color or texture, using the specified array of coordinates.

# Parameters

`coordinates`  
array of x and y coordinates: array( array( 'x' =\> 4, 'y' =\> 6 ), array( 'x' =\> 8, 'y' =\> 10 ) )

# Return Values

# Examples

<div class="example">

<div class="title">

`ImagickDraw::polyline` example

</div>

```
      
<?php
function polyline($strokeColor, $fillColor, $backgroundColor) {
    $draw = new \ImagickDraw();

    $draw->setStrokeOpacity(1);
    $draw->setStrokeColor($strokeColor);
    $draw->setFillColor($fillColor);

    $draw->setStrokeWidth(5);

    $points = [
        ['x' => 40 * 5, 'y' => 10 * 5],
        ['x' => 20 * 5, 'y' => 20 * 5],
        ['x' => 70 * 5, 'y' => 50 * 5],
        ['x' => 60 * 5, 'y' => 15 * 5]
    ];

    $draw->polyline($points);

    $image = new \Imagick();
    $image->newImage(500, 300, $backgroundColor);
    $image->setImageFormat("png");
    $image->drawImage($draw);

    header("Content-Type: image/png");
    echo $image->getImageBlob();
}

?>

      
```

</div>
