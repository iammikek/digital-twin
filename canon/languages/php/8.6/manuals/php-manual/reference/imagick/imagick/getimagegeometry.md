<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagick/getimagegeometry.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Imagick::getImageGeometry

Gets the width and height as an associative array

# Description

    array Imagick::getImageGeometry()

Returns the width and height as an associative array.

# Parameters

# Return Values

Returns an array with the width/height of the image.

# Errors/Exceptions

# Examples

<div class="example">

<div class="title">

Using `Imagick::getImageGeometry`

</div>

```
      
<?php
$imagick = new Imagick();
$imagick->newImage(100, 200, "black");
print_r($imagick->getImageGeometry());
?>

      
```

    Array
    (
        [width] => 100
        [height] => 200
    )

          

</div>
