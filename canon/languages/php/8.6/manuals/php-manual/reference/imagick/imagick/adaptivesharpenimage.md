<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagick/adaptivesharpenimage.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Imagick::adaptiveSharpenImage

Adaptively sharpen the image

# Description

    bool Imagick::adaptiveSharpenImage(float $radius, float $sigma, [int $channel = Imagick::CHANNEL_DEFAULT])

Adaptively sharpen the image by sharpening more intensely near image edges and less intensely far from edges.

# Parameters

`radius`  
The radius of the Gaussian, in pixels, not counting the center pixel. Use 0 for auto-select.

`sigma`  
The standard deviation of the Gaussian, in pixels.

`channel`  

# Return Values

# Examples

<div class="example">

<div class="title">

A `Imagick::adaptiveSharpenImage` example

</div>

Adaptively sharpen the image with radius 2 and sigma 1.

```
<?php
try {
    $image = new Imagick('image.png');
    $image->adaptiveSharpenImage(2,1);
} catch(ImagickException $e) {
    echo 'Error: ' , $e->getMessage();
    die();
}
header('Content-type: image/png');
echo $image;
?>

    
```

</div>

# See Also

`Imagick::sharpenImage`
