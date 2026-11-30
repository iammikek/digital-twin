<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagick/mergeimagelayers.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Imagick::mergeImageLayers

Merges image layers

# Description

    Imagick Imagick::mergeImageLayers(int $layer_method)

Merges image layers into one. This method is useful when working with image formats that use multiple layers such as PSD. The merging is controlled using the `layer_method` which defines how the layers are merged.

# Parameters

`layer_method`  
One of the `Imagick::LAYERMETHOD_*` constants

# Return Values

Returns an Imagick object containing the merged image.

# Errors/Exceptions

# Examples

<div class="example">

<div class="title">

`Imagick::mergeImageLayers`

</div>

```
      
<?php
function mergeImageLayers($layerMethodType, $imagePath1, $imagePath2) {

    $imagick = new \Imagick(realpath($imagePath1));

    $imagick2 = new \Imagick(realpath($imagePath2));
    $imagick->addImage($imagick2);
    $imagick->setImageFormat('png');

    $result = $imagick->mergeImageLayers($layerMethodType);
    header("Content-Type: image/png");
    echo $result->getImageBlob();
}

?>

      
```

</div>

# See Also

`Imagick::flattenImages`
