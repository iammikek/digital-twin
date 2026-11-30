<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagick/evaluateimage.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Imagick::evaluateImage

Applies an expression to an image

# Description

    bool Imagick::evaluateImage(int $op, float $constant, [int $channel = Imagick::CHANNEL_DEFAULT])

Applies an arithmetic, relational, or logical expression to an image. Use these operators to lighten or darken an image, to increase or decrease contrast in an image, or to produce the "negative" of an image.

# Parameters

`op`  
The evaluation operator

`constant`  
The value of the operator

`channel`  
Provide any channel constant that is valid for your channel mode. To apply to more than one channel, combine channeltype constants using bitwise operators. Refer to this list of [channel constants](#imagick.constants.channel).

# Return Values

# Errors/Exceptions

# Examples

<div class="example">

<div class="title">

Using `Imagick::evaluateImage`

</div>

Using evaluateImage to reduce opacity in an image.

```
<?php
// Create new object with the image
$im = new Imagick('example-alpha.png');

// Reduce the alpha by 50%
$im->evaluateImage(Imagick::EVALUATE_DIVIDE, 2, Imagick::CHANNEL_ALPHA);

// Output the image
header("Content-Type: image/png");
echo $im;
?>

   
```

</div>
