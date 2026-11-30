<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagick/setimageiterations.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Imagick::setImageIterations

Sets the image iterations

# Description

    bool Imagick::setImageIterations(int $iterations)

Sets the number of iterations an animated image is repeated.

# Parameters

`iterations`  
The number of iterations the image should loop over. Set to '0' to loop continuously.

# Return Values

# Errors/Exceptions

# Examples

<div class="example">

<div class="title">

Basic `Imagick::setImageIterations` usage

</div>

```
<?php

$imagick = new Imagick(realpath("Test.gif"));

$imagick = $imagick->coalesceImages();
$imagick->setImageIterations(1);
$imagick = $imagick->deconstructImages();

$imagick->writeImages('/path/to/save/OnceOnly.gif', true);

?>

    
```

</div>
