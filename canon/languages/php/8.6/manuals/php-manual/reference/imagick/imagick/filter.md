<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagick/filter.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Imagick::filter

Applies a custom convolution kernel to the image

# Description

    bool Imagick::filter(ImagickKernel $ImagickKernel, [int $channel = Imagick::CHANNEL_UNDEFINED])

Applies a custom convolution kernel to the image.

# Parameters

`ImagickKernel`  
An instance of ImagickKernel that represents either a single kernel or a linked series of kernels.

`channel`  

# Return Values

# Examples

<div class="example">

<div class="title">

`Imagick::filter`

</div>

```
      
<?php
function filter($imagePath) {
    $imagick = new \Imagick(realpath($imagePath));
    $matrix = [
        [-1, 0, -1],
        [0,  5,  0],
        [-1, 0, -1],
    ];
    
    $kernel = \ImagickKernel::fromMatrix($matrix);
    $strength = 0.5;    
    $kernel->scale($strength, \Imagick::NORMALIZE_KERNEL_VALUE);    
    $kernel->addUnityKernel(1 - $strength);

    $imagick->filter($kernel);
    header("Content-Type: image/jpg");
    echo $imagick->getImageBlob();
}

?>

      
```

</div>
