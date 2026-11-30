<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagick/transparentpaintimage.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Imagick::transparentPaintImage

Paints pixels transparent

# Description

    bool Imagick::transparentPaintImage(mixed $target, float $alpha, float $fuzz, bool $invert)

Paints pixels matching the target color transparent.

# Parameters

`target`  
The target color to paint

`alpha`  

`fuzz`  

`invert`  
If `true` paints any pixel that does not match the target color.

# Return Values

# Examples

<div class="example">

<div class="title">

`Imagick::transparentPaintImage`

</div>

```
      
<?php
function transparentPaintImage($color, $alpha, $fuzz) {
    $imagick = new \Imagick(realpath("images/BlueScreen.jpg"));

    //Need to be in a format that supports transparency
    $imagick->setimageformat('png');

    $imagick->transparentPaintImage(
        $color, $alpha, $fuzz * \Imagick::getQuantum(), false
    );

    //Not required, but helps tidy up left over pixels
    $imagick->despeckleimage();

    header("Content-Type: image/png");
    echo $imagick->getImageBlob();
}

?>

      
```

</div>
