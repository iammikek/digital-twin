<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagickdraw/polygon.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ImagickDraw::polygon

Draws a polygon

# Description

    bool ImagickDraw::polygon(array $coordinates)

Draws a polygon using the current stroke, stroke width, and fill color or texture, using the specified array of coordinates.

# Parameters

`coordinates`  
multidimensional array like array( array( 'x' =\> 3, 'y' =\> 4 ), array( 'x' =\> 2, 'y' =\> 6 ) );

# Return Values

# Examples

<div class="example">

<div class="title">

`ImagickDraw::polygon` example

</div>

```
      
<?php
function polygon($strokeColor, $fillColor, $backgroundColor) {

    $draw = new \ImagickDraw();

    $draw->setStrokeOpacity(1);
    $draw->setStrokeColor($strokeColor);
    $draw->setStrokeWidth(4);

    $draw->setFillColor($fillColor);

    $points = [
        ['x' => 40 * 5, 'y' => 10 * 5],
        ['x' => 20 * 5, 'y' => 20 * 5], 
        ['x' => 70 * 5, 'y' => 50 * 5], 
        ['x' => 60 * 5, 'y' => 15 * 5],
    ];

    $draw->polygon($points);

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
