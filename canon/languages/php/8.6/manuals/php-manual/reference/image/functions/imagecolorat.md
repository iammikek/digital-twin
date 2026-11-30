<!-- Source: PHP Documentation, php/doc-en, reference/image/functions/imagecolorat.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

imagecolorat

Get the index of the color of a pixel

# Description

    int imagecolorat(GdImage $image, int $x, int $y)

Returns the index of the color of the pixel at the specified location in the image specified by `image`.

If the image is a truecolor image, this function returns the RGB value of that pixel as integer. Use bitshifting and masking to access the distinct red, green and blue component values:

# Parameters

`x`  
x-coordinate of the point.

`y`  
y-coordinate of the point.

# Return Values

Returns the index of the color .

# Changelog

| Version | Description |
|---------|-------------|

# Examples

<div class="example">

<div class="title">

Access distinct RGB values

</div>

```
<?php
$im = imagecreatefrompng("php.png");
$rgb = imagecolorat($im, 10, 15);
$r = ($rgb >> 16) & 0xFF;
$g = ($rgb >> 8) & 0xFF;
$b = $rgb & 0xFF;

var_dump($r, $g, $b);
?>

    
```

    int(119)
    int(123)
    int(180)

        

</div>

<div class="example">

<div class="title">

Human-readable RGB values using `imagecolorsforindex`

</div>

```
<?php
$im = imagecreatefrompng("php.png");
$rgb = imagecolorat($im, 10, 15);

$colors = imagecolorsforindex($im, $rgb);

var_dump($colors);
?>

    
```

    array(4) {
      ["red"]=>
      int(119)
      ["green"]=>
      int(123)
      ["blue"]=>
      int(180)
      ["alpha"]=>
      int(127)
    }

        

</div>

# See Also

imagecolorset

imagecolorsforindex

imagesetpixel
