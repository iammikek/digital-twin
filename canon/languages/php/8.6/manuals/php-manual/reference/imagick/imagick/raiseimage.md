<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagick/raiseimage.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Imagick::raiseImage

Creates a simulated 3d button-like effect

# Description

    bool Imagick::raiseImage(int $width, int $height, int $x, int $y, bool $raise)

Creates a simulated three-dimensional button-like effect by lightening and darkening the edges of the image. Members width and height of raise_info define the width of the vertical and horizontal edge of the effect.

# Parameters

`width`  

`height`  

`x`  

`y`  

`raise`  

# Return Values

# Examples

<div class="example">

<div class="title">

`Imagick::raiseImage`

</div>

```
      
<?php
function raiseImage($imagePath, $width, $height, $x, $y, $raise) {
    $imagick = new \Imagick(realpath($imagePath));

    //x and y do nothing?
    $imagick->raiseImage($width, $height, $x, $y, $raise);
    header("Content-Type: image/jpg");
    echo $imagick->getImageBlob();
}

?>

      
```

</div>
