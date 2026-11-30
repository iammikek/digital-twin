<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagick/medianfilterimage.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Imagick::medianFilterImage

Applies a digital filter

# Description

    bool Imagick::medianFilterImage(float $radius)

Applies a digital filter that improves the quality of a noisy image. Each pixel is replaced by the median in a set of neighboring pixels as defined by radius.

# Parameters

`radius`  
The radius of the pixel neighborhood.

# Return Values

# Errors/Exceptions

# Examples

<div class="example">

<div class="title">

`Imagick::medianFilterImage`

</div>

```
      
<?php
function medianFilterImage($radius, $imagePath) {
    $imagick = new \Imagick(realpath($imagePath));
    @$imagick->medianFilterImage($radius);
    header("Content-Type: image/jpg");
    echo $imagick->getImageBlob();
}

?>

      
```

</div>
