<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagick/embossimage.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Imagick::embossImage

Returns a grayscale image with a three-dimensional effect

# Description

    bool Imagick::embossImage(float $radius, float $sigma)

Returns a grayscale image with a three-dimensional effect. We convolve the image with a Gaussian operator of the given radius and standard deviation (sigma). For reasonable results, radius should be larger than sigma. Use a radius of 0 and it will choose a suitable radius for you.

# Parameters

`radius`  
The radius of the effect

`sigma`  
The sigma of the effect

# Return Values

# Errors/Exceptions

# Examples

<div class="example">

<div class="title">

`Imagick::embossImage`

</div>

```
      
<?php
function embossImage($imagePath, $radius, $sigma) {
    $imagick = new \Imagick(realpath($imagePath));
    $imagick->embossImage($radius, $sigma);
    header("Content-Type: image/jpg");
    echo $imagick->getImageBlob();
}

?>

      
```

</div>
