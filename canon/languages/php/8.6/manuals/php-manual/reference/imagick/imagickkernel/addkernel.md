<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagickkernel/addkernel.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ImagickKernel::addKernel

Attach another kernel to a kernel list

# Description

    void ImagickKernel::addKernel(ImagickKernel $ImagickKernel)

Attach another kernel to this kernel to allow them to both be applied in a single morphology or filter function. Returns the new combined kernel.

# Parameters

`ImagickKernel`  

# Return Values

# Examples

<div class="example">

<div class="title">

`ImagickKernel::addKernel`

</div>

```
      
<?php
function addKernel($imagePath) {
    $matrix1 = [
        [-1, -1, -1],
        [ 0,  0,  0],
        [ 1,  1,  1],
    ];

    $matrix2 = [
        [-1,  0,  1],
        [-1,  0,  1],
        [-1,  0,  1],
    ];

    $kernel1 = ImagickKernel::fromMatrix($matrix1);
    $kernel2 = ImagickKernel::fromMatrix($matrix2);
    $kernel1->addKernel($kernel2);

    $imagick = new \Imagick(realpath($imagePath));
    $imagick->filter($kernel1);
    header("Content-Type: image/jpg");
    echo $imagick->getImageBlob();

}

?>

      
```

</div>
