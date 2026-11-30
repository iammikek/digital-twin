<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagick/fximage.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Imagick::fxImage

Evaluate expression for each pixel in the image

# Description

    Imagick Imagick::fxImage(string $expression, [int $channel = Imagick::CHANNEL_DEFAULT])

Evaluate expression for each pixel in the image. Consult [The Fx Special Effects Image Operator](https://www.imagemagick.org/script/fx.php) for more information.

# Parameters

`expression`  
The expression.

`channel`  
Provide any channel constant that is valid for your channel mode. To apply to more than one channel, combine channeltype constants using bitwise operators. Refer to this list of [channel constants](#imagick.constants.channel).

# Return Values

# Errors/Exceptions

# Examples

<div class="example">

<div class="title">

`Imagick::fxImage`

</div>

```
      
<?php
function fxImage() {
    $imagick = new \Imagick();
    $imagick->newPseudoImage(200, 200, "xc:white");

    $fx = 'xx=i-w/2; yy=j-h/2; rr=hypot(xx,yy); (.5-rr/140)*1.2+.5';
    $fxImage = $imagick->fxImage($fx);

    header("Content-Type: image/png");
    $fxImage->setimageformat('png');
    echo $fxImage->getImageBlob();
}

?>

      
```

</div>
