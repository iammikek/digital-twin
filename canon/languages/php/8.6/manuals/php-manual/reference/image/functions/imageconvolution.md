<!-- Source: PHP Documentation, php/doc-en, reference/image/functions/imageconvolution.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

imageconvolution

Apply a 3x3 convolution matrix, using coefficient and offset

# Description

    bool imageconvolution(GdImage $image, array $matrix, float $divisor, float $offset)

Applies a convolution matrix on the image, using the given coefficient and offset.

# Parameters

`matrix`  
A 3x3 matrix: an array of three arrays of three floats.

`divisor`  
The divisor of the result of the convolution, used for normalization.

`offset`  
Color offset.

# Return Values

# Changelog

| Version | Description |
|---------|-------------|

# Examples

<div class="example">

<div class="title">

Embossing the PHP.net logo

</div>

```
<?php
$image = imagecreatefromgif('http://www.php.net/images/php.gif');

$emboss = array(array(2, 0, 0), array(0, -1, 0), array(0, 0, -1));
imageconvolution($image, $emboss, 1, 127);

header('Content-Type: image/png');
imagepng($image, null, 9);
?>

    
```

![Output of example : Embossing the PHP.net logo](en/reference/image/figures/imageconvolution_emboss.png)

</div>

<div class="example">

<div class="title">

Gaussian blur

</div>

```
<?php
$image = imagecreatetruecolor(180,40);

// Writes the text and apply a gaussian blur on the image
imagestring($image, 5, 10, 8, 'Gaussian Blur Text', 0x00ff00);
$gaussian = array(array(1.0, 2.0, 1.0), array(2.0, 4.0, 2.0), array(1.0, 2.0, 1.0));
imageconvolution($image, $gaussian, 16, 0);

// Rewrites the text for comparison
imagestring($image, 5, 10, 18, 'Gaussian Blur Text', 0x00ff00);

header('Content-Type: image/png');
imagepng($image, null, 9);
?>

    
```

![Output of example : Gaussian blur](en/reference/image/figures/imageconvolution_gaussian.png)

</div>

# See Also

imagefilter
