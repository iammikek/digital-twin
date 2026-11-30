<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagick/functionimage.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Imagick::functionImage

Applies a function on the image

# Description

    bool Imagick::functionImage(int $function, array $arguments, [int $channel = Imagick::CHANNEL_DEFAULT])

Applies an arithmetic, relational, or logical expression to a pseudo image.

See also [ImageMagick v6 Examples - Image Transformations — Function, Multi-Argument Evaluate](https://usage.imagemagick.org/transform/#function)

# Parameters

`function`  
Refer to this list of [function constants](#imagick.constants.function)

`arguments`  
Array of arguments to pass to this function.

# Return Values

# Errors/Exceptions

# Examples

<div class="example">

<div class="title">

Create a sinusoidal gradient

</div>

```
<?php
$imagick = new Imagick();
$imagick->newPseudoImage(200, 200, 'gradient:black-white');
$arguments = array(3, -90);
$imagick->functionImage(Imagick::FUNCTION_SINUSOID, $arguments);

header("Content-Type: image/png");
$imagick->setImageFormat("png");
echo $imagick->getImageBlob();
?>

    
```

![Output of create a sinusoidal gradient](en/reference/imagick/figures/functionImage_sinusoidal.png)

</div>

<div class="example">

<div class="title">

Create a gradient from the polynomial (4x^2 - 4x + 1)

</div>

```
<?php
$imagick = new Imagick();
$imagick->newPseudoImage(200, 200, 'gradient:black-white');
$arguments = array(4, -4, 1);
$imagick->functionImage(Imagick::FUNCTION_POLYNOMIAL, $arguments);

header("Content-Type: image/png");
$imagick->setimageformat("png");
echo $imagick->getImageBlob();
?>

    
```

![Output of create a polynomial gradient](en/reference/imagick/figures/functionImage_polynomial.png)

</div>

<div class="example">

<div class="title">

Create a complex gradient from the polynomial (4x^2 - 4x^2 + 1) modulated by a sinusoidal gradient

</div>

```
<?php
$imagick1 = new Imagick();
$imagick1->newPseudoImage(200, 200, 'gradient:black-white');
$arguments = array(9, -90);
$imagick1->functionImage(Imagick::FUNCTION_SINUSOID, $arguments);

$imagick2 = new Imagick();
$imagick2->newPseudoImage(200, 200, 'gradient:black-white');
$arguments = array(0.5, 0);
$imagick2->functionImage(Imagick::FUNCTION_SINUSOID, $arguments);
$imagick1->compositeimage($imagick2, Imagick::COMPOSITE_MULTIPLY, 0, 0);

header("Content-Type: image/png");
$imagick1->setImageFormat("png");
echo $imagick1->getImageBlob();
?>

    
```

![Output of create complex gradient](en/reference/imagick/figures/functionImage_multiplied.png)

</div>
