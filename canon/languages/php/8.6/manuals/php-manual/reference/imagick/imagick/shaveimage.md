<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagick/shaveimage.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Imagick::shaveImage

Shaves pixels from the image edges

# Description

    bool Imagick::shaveImage(int $columns, int $rows)

Shaves pixels from the image edges. It allocates the memory necessary for the new Image structure and returns a pointer to the new image.

# Parameters

`columns`  

`rows`  

# Return Values

# Examples

<div class="example">

<div class="title">

`Imagick::shaveImage`

</div>

```
      
<?php
function shaveImage($imagePath) {
    $imagick = new \Imagick(realpath($imagePath));
    $imagick->shaveImage(100, 50);
    header("Content-Type: image/jpg");
    echo $imagick->getImageBlob();
}

?>

      
```

</div>
