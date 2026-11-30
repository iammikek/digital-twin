<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagick/newpseudoimage.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Imagick::newPseudoImage

Creates a new image

# Description

    bool Imagick::newPseudoImage(int $columns, int $rows, string $pseudoString)

Creates a new image using ImageMagick pseudo-formats.

# Parameters

`columns`  
columns in the new image

`rows`  
rows in the new image

`pseudoString`  
string containing pseudo image definition.

# Return Values

# Errors/Exceptions

# Examples

<div class="example">

<div class="title">

`Imagick::newPseudoImage`

</div>

```
      
<?php
function newPseudoImage($canvasType) {
    $imagick = new \Imagick();
    $imagick->newPseudoImage(300, 300, $canvasType);
    $imagick->setImageFormat("png");
    header("Content-Type: image/png");
    echo $imagick->getImageBlob();
}

//newPseudoImage('gradient:red-rgba(64, 255, 255, 0.5)');
//newPseudoImage("radial-gradient:red-blue");
newPseudoImage("plasma:fractal");

?>

      
```

</div>
